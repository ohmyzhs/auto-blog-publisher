#!/usr/bin/env python3
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def slugify(value: str) -> str:
    cleaned = "".join(ch.lower() if ch.isalnum() else "-" for ch in value.strip())
    while "--" in cleaned:
        cleaned = cleaned.replace("--", "-")
    return cleaned.strip("-") or "post"


def main() -> int:
    parser = argparse.ArgumentParser(description="Save a generated blog post artifact as JSON and Markdown")
    parser.add_argument("--title", required=True)
    parser.add_argument("--platform", default="local-only")
    parser.add_argument("--mode", default="draft")
    parser.add_argument("--body-file", required=True)
    parser.add_argument("--tags", default="")
    parser.add_argument("--output-dir", default="artifacts")
    parser.add_argument("--metadata-json", default="{}")
    args = parser.parse_args()

    body = Path(args.body_file).read_text(encoding="utf-8")
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    stem = f"{stamp}-{slugify(args.title)}"
    md_path = output_dir / f"{stem}.md"
    json_path = output_dir / f"{stem}.json"

    tags = [t.strip() for t in args.tags.split(",") if t.strip()]
    metadata = json.loads(args.metadata_json)

    payload = {
        "timestamp": stamp,
        "title": args.title,
        "platform": args.platform,
        "mode": args.mode,
        "tags": tags,
        "body": body,
        "metadata": metadata,
        "status": "saved-local",
    }

    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    md_path.write_text(f"# {args.title}\n\n{body}\n", encoding="utf-8")

    print(json.dumps({"json": str(json_path), "markdown": str(md_path)}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
