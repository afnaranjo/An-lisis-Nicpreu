#!/usr/bin/env python3
"""Intercambia el authorization_code por access + refresh tokens.

Uso: python scripts/exchange_code.py <CODE>

El code expira en ~30 segundos. Hay que canjearlo inmediatamente despues
de obtenerlo de la URL de httpbin.
"""
import json
import os
import sys
import requests

TOKEN_FILE = os.path.join(os.path.dirname(__file__), "..", "oauth_tokens.json")
CLIENT_ID = "local.69e035dec705c1.24830168"
CLIENT_SECRET = "dL34KGVC6HoCq5bmXCyOIh4XAV3tu5LiG9WRSyioD4cwSkKZO8"
REDIRECT_URI = "https://httpbin.org/get"


def main():
    if len(sys.argv) < 2:
        print("Uso: python scripts/exchange_code.py <CODE>")
        sys.exit(1)

    code = sys.argv[1].strip()
    print(f"Canjeando code: {code[:10]}...")

    resp = requests.get(
        "https://oauth.bitrix.info/oauth/token/",
        params={
            "grant_type": "authorization_code",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "code": code,
            "redirect_uri": REDIRECT_URI,
        },
        timeout=30,
    )

    data = resp.json()

    if "error" in data:
        print(f"ERROR: {data['error']} - {data.get('error_description', '')}")
        sys.exit(1)

    tokens = {
        "access_token": data["access_token"],
        "refresh_token": data["refresh_token"],
        "expires_in": data.get("expires_in", 3600),
        "domain": data.get("domain", "nicpreu.bitrix24.es"),
        "member_id": data.get("member_id", ""),
        "server_endpoint": data.get("server_endpoint", ""),
    }

    with open(TOKEN_FILE, "w") as f:
        json.dump(tokens, f, indent=2)

    print(f"OK access_token:  {tokens['access_token'][:15]}...")
    print(f"OK refresh_token: {tokens['refresh_token'][:15]}...")

    # Verificar
    test = requests.get(
        "https://nicpreu.bitrix24.es/rest/profile.json",
        params={"auth": tokens["access_token"]},
    ).json()
    if "result" in test:
        print(f"OK conectado como: {test['result']['NAME']} {test['result']['LAST_NAME']}")


if __name__ == "__main__":
    main()
