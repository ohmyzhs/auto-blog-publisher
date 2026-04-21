#!/usr/bin/env python3
import argparse
from workflow_db import connect, init_db


def main() -> int:
    parser = argparse.ArgumentParser(description='Render a shortlist delivery message')
    parser.add_argument('--db', required=True)
    parser.add_argument('--date', required=True)
    args = parser.parse_args()

    init_db(args.db)
    conn = connect(args.db)
    rows = conn.execute(
        'SELECT item_index, title, source_name, canonical_url FROM shortlist_items WHERE run_date = ? ORDER BY item_index',
        (args.date,)
    ).fetchall()
    conn.close()

    if not rows:
        print('No shortlist found')
        return 1

    print(f'{args.date} 해외 IT 글감 20선')
    print('번호를 보내주면 그 주제로 글을 작성해서 Blogger에 올릴게.')
    for row in rows:
        print(f"\n{row['item_index']}. {row['title']}")
        print(f"- Source: {row['source_name']}")
        print(f"- Link: {row['canonical_url']}")
    print('\n예: 3 / 3번 / 2026-04-21 3번')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
