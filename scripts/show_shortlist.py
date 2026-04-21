#!/usr/bin/env python3
import argparse
from workflow_db import connect, init_db


def main() -> int:
    parser = argparse.ArgumentParser(description='Show shortlist items for a date')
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

    print(f'{args.date} 글감 목록')
    for row in rows:
        print(f"{row['item_index']}. {row['title']}")
        print(f"   - Source: {row['source_name']}")
        print(f"   - Link: {row['canonical_url']}")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
