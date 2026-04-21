#!/usr/bin/env python3
import json
from pathlib import Path
from urllib import request, parse, error

TOKEN_URL = "https://oauth2.googleapis.com/token"


def refresh_access_token(client_id: str, client_secret: str, refresh_token: str) -> dict:
    payload = parse.urlencode({
        "client_id": client_id,
        "client_secret": client_secret,
        "refresh_token": refresh_token,
        "grant_type": "refresh_token",
    }).encode("utf-8")
    req = request.Request(TOKEN_URL, data=payload, method="POST")
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    try:
        with request.urlopen(req) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except error.HTTPError as exc:
        details = exc.read().decode("utf-8")
        raise RuntimeError(f"Token refresh failed: {details}") from exc


def load_config(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))
