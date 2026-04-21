#!/usr/bin/env python3
import argparse
import re
from workflow_db import connect, init_db


def parse_index(text: str):
    match = re.search(r'(\d+)', text)
    return int(match.group(1)) if match else None


def main() -> int:
    parser = argparse.ArgumentParser(description='Resolve a user selection against recent shortlists')
    parser.add_argument('--db', required=True)
    parser.add_argument('--text', required=True)
    args = parser.parse_args()

    init_db(args.db)
    index = parse_index(args.text)
    if index is None:
        print('no-index')
        return 1

    conn = connect(args.db)
    row = conn.execute(
        'SELECT run_date FROM shortlist_items GROUP BY run_date ORDER BY run_date DESC LIMIT 1'
    ).fetchone()
    conn.close()
    if not row:
        print('no-shortlist')
        return 1
    print(f"{row['run_date']}#{index}")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
