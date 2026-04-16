#!/usr/bin/env python3
"""Helper para llamadas a Bitrix24.

Uso:
    from scripts.bitrix_api import call_wh, call_oauth, refresh_if_needed

    # Webhook (solo lectura)
    r = call_wh('crm.deal.list', {'filter': {'CATEGORY_ID': 24}})

    # OAuth (escritura)
    r = call_oauth('crm.deal.update', {'id': 123, 'fields': {...}})
"""
import json
import os
import time
import requests
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKEN_FILE = ROOT / "oauth_tokens.json"
WEBHOOK_BASE = "https://nicpreu.bitrix24.es/rest/1/asshnrxadv8n38oi"
OAUTH_BASE = "https://nicpreu.bitrix24.es/rest"


def _load_tokens():
    if not TOKEN_FILE.exists():
        raise FileNotFoundError(f"No existe {TOKEN_FILE}. Ejecuta refresh_token.py")
    with open(TOKEN_FILE) as f:
        return json.load(f)


def get_access_token():
    return _load_tokens()["access_token"]


def call_wh(method, params=None, timeout=30):
    """Llamada via webhook (solo lectura)."""
    url = f"{WEBHOOK_BASE}/{method}"
    r = requests.post(url, json=params or {}, timeout=timeout)
    return r.json()


def call_oauth(method, params=None, timeout=30, retry=True):
    """Llamada via OAuth (escritura). Refresca token si expiro."""
    tokens = _load_tokens()
    body = dict(params or {})
    body["auth"] = tokens["access_token"]
    url = f"{OAUTH_BASE}/{method}"
    r = requests.post(url, json=body, timeout=timeout).json()

    if retry and isinstance(r, dict) and r.get("error") in (
        "expired_token",
        "invalid_token",
        "NO_AUTH_FOUND",
    ):
        # Intentar refresh y reintentar una vez
        import subprocess
        subprocess.run(
            ["python", str(ROOT / "scripts" / "refresh_token.py")],
            check=False,
        )
        return call_oauth(method, params, timeout, retry=False)

    return r


def paginated(method, params, webhook=True, max_pages=200):
    """Generador que pagina todos los resultados."""
    params = dict(params or {})
    start = 0
    page = 0
    while page < max_pages:
        params["start"] = start
        call = call_wh if webhook else call_oauth
        r = call(method, params)
        if "error" in r:
            raise RuntimeError(f"API error en {method}: {r}")
        for item in r.get("result", []):
            yield item
        nxt = r.get("next")
        if nxt is None:
            break
        start = nxt
        page += 1
        time.sleep(0.05)


# Mapeos de referencia rapida
USER_MAP = {
    "1": "Admin",
    "4": "Wendalhina",
    "12": "Robinson",
    "98": "Narcisa",
    "252": "David",
    "46892": "Alex",
    "50436": "Delia",
    "54666": "Carolina",
    "40724": "Michelle",
    "54650": "Domenica (ex)",
}

STAGE_NAMES_P24 = {
    "C24:UC_Q35NXI": "POR_ASIGNAR",
    "C24:UC_4XJAJT": "REG_BOT_INC",
    "C24:UC_V96427": "Nombre",
    "C24:UC_F2HX34": "REG_BOT_COMP",
    "C24:UC_ZBTBY5": "ASIGNADO",
    "C24:NEW": "CONTACTAR",
    "C24:UC_R5HSAU": "SIN_RESPUESTA",
    "C24:EXECUTING": "EVALUACION",
    "C24:UC_FLYPM3": "INTERESADO",
    "C24:UC_ZNNC20": "SE_DIO_INFO",
    "C24:PREPARATION": "CITA",
    "C24:UC_8VJKKI": "NO_ASISTIO",
    "C24:UC_06GZFK": "OBJECIONES",
    "C24:UC_JEI6IV": "INSCRIBIR",
    "C24:UC_S7YTJ8": "PROX_COMPRA",
    "C24:FINAL_INVOICE": "FACTURA",
    "C24:UC_EUPHYA": "FB_IG",
    "C24:WON": "GANADO",
    "C24:LOSE": "PERDIDO",
    "C24:APOLOGY": "ANALIZAR_FALLA",
}


if __name__ == "__main__":
    # Test rapido
    r = call_wh("profile.json")
    print("Conectado:", r.get("result", {}).get("NAME"))
