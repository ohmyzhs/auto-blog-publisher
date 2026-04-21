#!/usr/bin/env python3
import argparse
import json
from pathlib import Path
from urllib import request, error, parse


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a Blogger post with an OAuth bearer token")
    parser.add_argument("--blog-id", required=True)
    parser.add_argument("--access-token", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--body-file", required=True)
    parser.add_argument("--mode", choices=["draft", "publish"], default="draft")
    args = parser.parse_args()

    body = Path(args.body_file).read_text(encoding="utf-8")
    query = "isDraft=true" if args.mode == "draft" else ""
    endpoint = f"https://www.googleapis.com/blogger/v3/blogs/{args.blog_id}/posts"
    if query:
        endpoint += "?" + query

    payload = json.dumps({"title": args.title, "content": body}).encode("utf-8")
    req = request.Request(endpoint, data=payload, method="POST")
    req.add_header("Authorization", f"Bearer {args.access_token}")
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
