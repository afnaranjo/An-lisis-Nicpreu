#!/usr/bin/env python3
"""Refresca el access_token OAuth de Bitrix24.

Uso: python scripts/refresh_token.py

- Lee oauth_tokens.json
- Intercambia refresh_token por nuevo access_token
- Guarda los nuevos tokens en oauth_tokens.json
- Si el refresh_token expiró, muestra URL para re-autorizar
"""
import json
import os
import sys
import requests

TOKEN_FILE = os.path.join(os.path.dirname(__file__), "..", "oauth_tokens.json")
CLIENT_ID = "local.69e035dec705c1.24830168"
CLIENT_SECRET = "dL34KGVC6HoCq5bmXCyOIh4XAV3tu5LiG9WRSyioD4cwSkKZO8"
REDIRECT_URI = "https://httpbin.org/get"
PORTAL = "nicpreu.bitrix24.es"


def refresh():
    if not os.path.exists(TOKEN_FILE):
        print(f"ERROR: No existe {TOKEN_FILE}")
        print("Crea el archivo con al menos {'refresh_token': 'xxx'}")
        sys.exit(1)

    with open(TOKEN_FILE) as f:
        tokens = json.load(f)

    rt = tokens.get("refresh_token")
    if not rt:
        print("ERROR: No hay refresh_token en el archivo.")
        sys.exit(1)

    print(f"Usando refresh_token: {rt[:10]}...{rt[-6:]}")

    resp = requests.get(
        "https://oauth.bitrix.info/oauth/token/",
        params={
            "grant_type": "refresh_token",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "refresh_token": rt,
        },
        timeout=30,
    )

    data = resp.json()

    if "error" in data:
        print(f"ERROR: {data['error']} - {data.get('error_description', '')}")
        if data["error"] == "expired_token":
            print("\nEl refresh_token expiro. Necesitas nueva autorizacion.")
            print("\nAbre esta URL en INCOGNITO:")
            print(
                f"https://{PORTAL}/oauth/authorize/"
                f"?client_id={CLIENT_ID}"
                f"&response_type=code"
                f"&redirect_uri={REDIRECT_URI}"
            )
            print(
                "\nCopia el valor del 'code' de httpbin y ejecuta:"
                "\n  python scripts/exchange_code.py <CODE>"
            )
        sys.exit(1)

    new_tokens = {
        "access_token": data["access_token"],
        "refresh_token": data["refresh_token"],
        "expires_in": data.get("expires_in", 3600),
        "domain": data.get("domain", PORTAL),
        "member_id": data.get("member_id", ""),
        "server_endpoint": data.get("server_endpoint", ""),
    }

    with open(TOKEN_FILE, "w") as f:
        json.dump(new_tokens, f, indent=2)

    print(f"OK access_token: {new_tokens['access_token'][:10]}...")
    print(f"OK refresh_token: {new_tokens['refresh_token'][:10]}...")
    return new_tokens


if __name__ == "__main__":
    refresh()
