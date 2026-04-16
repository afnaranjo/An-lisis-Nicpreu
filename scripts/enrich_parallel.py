#!/usr/bin/env python3
"""Enriquece deals con:
- Llamadas efectivas (>=30s)
- Mensajes de chat del cliente (authorId < 0)
- Comentarios de timeline de los asesores
- Tareas CRM_TODO con descripciones

Persiste progreso incremental en analisis/enriched_all.json.
Se puede interrumpir y reanudar sin perder trabajo.
"""
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

# Importar helpers
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bitrix_api import call_wh, USER_MAP

ROOT = Path(__file__).resolve().parent.parent
INPUT = ROOT / "analisis" / "maestro.json"
OUTPUT = ROOT / "analisis" / "enriched_all.json"
MAX_WORKERS = 8
SAVE_EVERY = 50


def parse_dt(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("+03:00", "").replace("+00:00", ""))
    except Exception:
        return None


def enrich_deal(d):
    """Enriquece un deal con toda la evidencia de contacto real."""
    deal_id = d["ID"]
    result = {
        "id": deal_id,
        "stage_id": d["STAGE_ID"],
        "vendedor": USER_MAP.get(d.get("ASSIGNED_BY_ID", "?"), d.get("ASSIGNED_BY_ID", "?")),
        "opp": float(d.get("OPPORTUNITY") or 0),
        "date_create": (d.get("DATE_CREATE") or "")[:10],
        "date_modify": (d.get("DATE_MODIFY") or "")[:10],
        "source_id": d.get("SOURCE_ID", ""),
    }

    try:
        # 1. Llamadas
        v = call_wh(
            "voximplant.statistic.get",
            {"FILTER": {"CRM_ENTITY_TYPE": "DEAL", "CRM_ENTITY_ID": deal_id}},
        )
        calls = v.get("result", []) if isinstance(v, dict) else []
        effective = [c for c in calls if int(c.get("CALL_DURATION", 0)) >= 30]
        last_call = max((c.get("CALL_START_DATE", "") for c in effective), default="") if effective else ""

        result["calls_total"] = len(calls)
        result["calls_effective"] = len(effective)
        result["last_effective_call"] = last_call or None

        # 2. Sesiones de chat
        acts = call_wh(
            "crm.activity.list",
            {
                "filter": {
                    "OWNER_TYPE_ID": 2,
                    "OWNER_ID": deal_id,
                    "PROVIDER_ID": "IMOPENLINES_SESSION",
                },
                "order": {"CREATED": "DESC"},
            },
        )
        sessions = acts.get("result", []) if isinstance(acts, dict) else []

        client_msgs = 0
        last_client_msg = None
        sample = None

        # Solo leer la sesion mas reciente por velocidad (bajar a 3 si es critico)
        for sess in sessions[:1]:
            sid = sess.get("ASSOCIATED_ENTITY_ID")
            if not sid:
                continue
            try:
                h = call_wh("imopenlines.session.history.get", {"SESSION_ID": int(sid)})
            except Exception:
                continue
            if not isinstance(h.get("result"), dict):
                continue
            msgs = h["result"].get("message", {})
            for _mid, msg in msgs.items():
                author = msg.get("authorId")
                text = (msg.get("text") or "").strip()
                if not text or author is None:
                    continue
                try:
                    aid = int(author)
                except Exception:
                    continue
                if aid < 0:  # cliente
                    client_msgs += 1
                    mdate = msg.get("date", "")
                    if not last_client_msg or mdate > last_client_msg:
                        last_client_msg = mdate
                    if not sample:
                        sample = text[:200]

        result["client_msgs"] = client_msgs
        result["last_client_msg"] = last_client_msg
        result["sample_client_msg"] = sample
        result["num_sessions"] = len(sessions)

        # 3. Comentarios de timeline
        com = call_wh(
            "crm.timeline.comment.list",
            {
                "filter": {"ENTITY_TYPE": "deal", "ENTITY_ID": deal_id},
                "order": {"CREATED": "DESC"},
                "select": ["ID", "COMMENT", "CREATED", "AUTHOR_ID"],
            },
        )
        comments = com.get("result", []) if isinstance(com, dict) else []
        last_comment = comments[0] if comments else None
        result["timeline_comments"] = len(comments)
        result["last_comment"] = (
            {
                "text": (last_comment.get("COMMENT") or "")[:300],
                "created": last_comment.get("CREATED", "")[:16],
                "author": last_comment.get("AUTHOR_ID"),
            }
            if last_comment
            else None
        )

        # 4. Tareas CRM_TODO con descripcion
        tasks = call_wh(
            "crm.activity.list",
            {
                "filter": {
                    "OWNER_TYPE_ID": 2,
                    "OWNER_ID": deal_id,
                    "PROVIDER_ID": "CRM_TODO",
                },
                "order": {"CREATED": "DESC"},
            },
        )
        todos = tasks.get("result", []) if isinstance(tasks, dict) else []
        result["todos_total"] = len(todos)
        last_todo = todos[0] if todos else None
        result["last_todo"] = (
            {
                "subject": (last_todo.get("SUBJECT") or "")[:200],
                "description": (last_todo.get("DESCRIPTION") or "")[:300],
                "created": last_todo.get("CREATED", "")[:16],
            }
            if last_todo
            else None
        )

        # 5. Calcular metricas derivadas
        # Ultima interaccion real (llamada efectiva, msg cliente, comentario asesor)
        candidates = [
            result.get("last_effective_call"),
            result.get("last_client_msg"),
            result.get("last_comment", {}).get("created") if result.get("last_comment") else None,
        ]
        candidates = [c for c in candidates if c]
        last_real = max(candidates) if candidates else None
        result["last_real_interaction"] = last_real

        days_since = None
        if last_real:
            dt = parse_dt(last_real)
            if dt:
                days_since = (datetime.now() - dt).days
        result["days_since_real"] = days_since

        # Es lead real?
        result["is_real_lead"] = (
            result["calls_effective"] > 0
            or result["client_msgs"] > 0
            or result["timeline_comments"] > 0
        )

    except Exception as e:
        result["error"] = str(e)[:200]

    return result


def main():
    if not INPUT.exists():
        print(f"ERROR: No existe {INPUT}. Ejecuta descarga_maestra.py primero.")
        sys.exit(1)

    with open(INPUT) as f:
        data = json.load(f)
    deals = data["deals"]

    # Cargar progreso previo
    done_ids = set()
    results = []
    if OUTPUT.exists():
        with open(OUTPUT) as f:
            results = json.load(f)
        done_ids = {r["id"] for r in results}
        print(f"Progreso previo: {len(done_ids)} deals")

    pending = [d for d in deals if d["ID"] not in done_ids]
    print(f"Pendientes: {len(pending)} (de {len(deals)} totales)")

    if not pending:
        print("OK Ya estan todos procesados")
        return

    start = time.time()
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futures = {ex.submit(enrich_deal, d): d["ID"] for d in pending}
        completed = 0
        for f in as_completed(futures):
            r = f.result()
            if r:
                results.append(r)
            completed += 1

            if completed % SAVE_EVERY == 0:
                OUTPUT.parent.mkdir(parents=True, exist_ok=True)
                with open(OUTPUT, "w") as fh:
                    json.dump(results, fh, ensure_ascii=False)
                elapsed = time.time() - start
                rate = completed / elapsed
                eta = (len(pending) - completed) / rate if rate > 0 else 0
                print(f"  {completed}/{len(pending)} | {rate:.1f}/s | ETA {eta:.0f}s")

    # Guardar final
    with open(OUTPUT, "w") as fh:
        json.dump(results, fh, ensure_ascii=False)
    print(f"\nOK Total: {len(results)}")


if __name__ == "__main__":
    main()
