#!/usr/bin/env python3
"""Descarga todos los deals abiertos del P24 + Analizar Falla.

Genera analisis/maestro.json con todos los campos relevantes.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bitrix_api import call_wh, STAGE_NAMES_P24

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "analisis" / "maestro.json"

FIELDS = [
    "ID", "TITLE", "STAGE_ID", "STAGE_SEMANTIC_ID",
    "ASSIGNED_BY_ID", "DATE_CREATE", "DATE_MODIFY",
    "OPPORTUNITY", "SOURCE_ID", "SOURCE_DESCRIPTION",
    "CONTACT_ID", "COMPANY_ID",
    "LAST_ACTIVITY_TIME", "LAST_ACTIVITY_BY",
    "CLOSEDATE",
    # Campos [P24] activos
    "UF_CRM_1725315658652",   # Quien escribe
    "UF_CRM_1725316234322",   # Servicio busca
    "UF_CRM_1725316103756",   # Ciudad
    "UF_CRM_1732926145957",   # Modalidad
    "UF_CRM_1733434105948",   # Campaña
    # Campos nuevos
    "UF_CRM_ESTADO_ACADEMICO",
    "UF_CRM_TEMPERATURA_LEAD",
    "UF_CRM_INTENTOS_CONTACTO",
    "UF_CRM_INTENTOS_AGOTADOS",
    "UF_CRM_MOTIVO_CIERRE_V2",
    # Historicos
    "UF_CRM_1726147677242",   # Motivo perdida historico
    "UF_CRM_1773373498211",   # NIC Nivel historico
]


def main():
    print("Descargando deals abiertos + Analizar Falla del Pipeline 24...\n")
    
    all_deals = []
    for filt_name, filt in [("abiertos", {"STAGE_SEMANTIC_ID": "P"}),
                              ("analizar_falla", {"STAGE_ID": "C24:APOLOGY"})]:
        print(f"  Descargando {filt_name}...")
        start = 0
        count = 0
        while True:
            r = call_wh("crm.deal.list", {
                "filter": {"CATEGORY_ID": 24, **filt},
                "select": FIELDS,
                "start": start
            })
            batch = r.get("result", [])
            all_deals.extend(batch)
            count += len(batch)
            if r.get("next") is not None:
                start = r["next"]
                time.sleep(0.05)
            else:
                break
        print(f"    {count} deals")
    
    # Deduplicar
    seen, deals = set(), []
    for d in all_deals:
        if d["ID"] not in seen:
            seen.add(d["ID"])
            deals.append(d)
    
    # Resumen por etapa
    by_stage = {}
    for d in deals:
        s = d["STAGE_ID"]
        by_stage.setdefault(s, []).append(d["ID"])
    
    print(f"\nTotal: {len(deals)} deals")
    print("\nDistribucion:")
    for s, ids in sorted(by_stage.items(), key=lambda x: -len(x[1])):
        print(f"  {STAGE_NAMES_P24.get(s, s):20s}: {len(ids):>4d}")
    
    # Guardar
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT, "w") as f:
        json.dump({"deals": deals, "by_stage": by_stage}, f, ensure_ascii=False)
    print(f"\nOK guardado en {OUTPUT}")


if __name__ == "__main__":
    main()
