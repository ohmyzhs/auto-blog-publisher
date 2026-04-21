#!/usr/bin/env python3
import argparse
import json
import subprocess
import tempfile
from datetime import datetime
from pathlib import Path

from blogger_auth import load_config, refresh_access_token


def choose_topic(config: dict) -> str:
    seeds = config.get("topicSeeds") or ["automation"]
    day = datetime.utcnow().day
    return seeds[day % len(seeds)]


def generate_post(topic: str, config: dict) -> tuple[str, str, list[str]]:
    tone = config.get("style", {}).get("tone", "clear and practical")
    min_words = config.get("style", {}).get("minWords", 900)
    title = f"{topic}에 대해 지금 정리해둘 만한 것들"
    body = f"""<h1>{title}</h1>
<p>이 글은 자동 생성된 Blogger 초안입니다.</p>
<p>오늘의 주제는 <strong>{topic}</strong>입니다. 독자가 빠르게 핵심을 파악할 수 있도록 실제 활용 관점에서 정리합니다.</p>
<h2>왜 지금 이 주제가 중요한가</h2>
<p>{topic}은 최근 검색 관심과 실사용 맥락이 함께 생기는 분야라서, 단순 소개보다 실제 적용 포인트를 짚는 글이 더 유용합니다.</p>
<h2>핵심 포인트</h2>
<p>첫째, 기본 개념을 짧게 정리합니다. 둘째, 실제 사용 장면을 제시합니다. 셋째, 흔한 실수와 피하는 방법을 함께 적습니다.</p>
<h2>실전 적용</h2>
<p>독자는 이 주제를 읽고 바로 행동할 수 있어야 합니다. 그래서 정의보다 체크리스트, 비교, 예시 위주로 설명합니다.</p>
<h2>마무리</h2>
<p>이 초안은 {tone} 톤을 기준으로 생성되었습니다. 필요하면 실제 사례와 경험담을 추가해 더 강한 글로 다듬을 수 있습니다.</p>
<p>목표 분량은 약 {min_words}단어 수준이며, 운영 단계에서는 외부 트렌드 소스를 붙여 주제를 더 정교하게 고를 수 있습니다.</p>
"""
    tags = [topic.replace(" ", "-"), "blogger", "auto-post"]
    return title, body, tags


def save_body(body: str) -> str:
    temp_dir = Path("/Users/gabriel.k/.openclaw/workspace/auto-blog-publisher/runtime")
    temp_dir.mkdir(parents=True, exist_ok=True)
    path = temp_dir / f"post-{datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')}.html"
    path.write_text(body, encoding="utf-8")
    return str(path)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Blogger auto-post workflow")
    parser.add_argument("--config", required=True)
    parser.add_argument("--mode", choices=["draft", "publish"], default=None)
    args = parser.parse_args()

    config = load_config(args.config)
    token_data = refresh_access_token(
        client_id=config["clientId"],
        client_secret=config["clientSecret"],
        refresh_token=config["refreshToken"],
    )
    access_token = token_data["access_token"]

    topic = choose_topic(config)
    title, body, _tags = generate_post(topic, config)
    body_file = save_body(body)
    mode = args.mode or config.get("defaultMode", "draft")

    cmd = [
        "python3",
        "/Users/gabriel.k/.openclaw/workspace/auto-blog-publisher/scripts/publish_blogger.py",
        "--blog-id", config["blogId"],
        "--access-token", access_token,
        "--title", title,
        "--body-file", body_file,
        "--mode", mode,
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(json.dumps({
        "topic": topic,
        "title": title,
        "mode": mode,
        "bodyFile": body_file,
        "returncode": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
    }, ensure_ascii=False, indent=2))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
