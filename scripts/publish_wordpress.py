#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
from urllib import request, error
import base64


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish or save a draft to WordPress via REST API")
    parser.add_argument("--site-url", required=True)
    parser.add_argument("--username", required=True)
    parser.add_argument("--app-password", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--body-file", required=True)
    parser.add_argument("--status", choices=["draft", "pending", "publish"], default="draft")
    args = parser.parse_args()

    body = Path(args.body_file).read_text(encoding="utf-8")
    endpoint = args.site_url.rstrip("/") + "/wp-json/wp/v2/posts"
    payload = json.dumps({"title": args.title, "content": body, "status": args.status}).encode("utf-8")

    token = base64.b64encode(f"{args.username}:{args.app-password}".encode("utf-8")).decode("ascii")
    req = request.Request(endpoint, data=payload, method="POST")
    req.add_header("Authorization", f"Basic {token}")
    req.add_header("Content-Type", "application/json")

    try:
        with request.urlopen(req) as resp:
            print(resp.read().decode("utf-8"))
            return 0
    except error.HTTPError as exc:
        print(exc.read().decode("utf-8"))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
