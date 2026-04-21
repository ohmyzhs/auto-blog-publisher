#!/usr/bin/env python3
import argparse
from datetime import datetime
from workflow_db import connect, init_db


def main() -> int:
    parser = argparse.ArgumentParser(description='Record a selected shortlist item')
    parser.add_argument('--db', required=True)
    parser.add_argument('--date', required=True)
    parser.add_argument('--index', required=True, type=int)
    args = parser.parse_args()

    init_db(args.db)
    conn = connect(args.db)
    now = datetime.utcnow().isoformat()
    with conn:
        conn.execute(
            'INSERT OR REPLACE INTO selections(run_date, item_index, selected_at, publish_status) VALUES (?, ?, ?, ?)',
            (args.date, args.index, now, 'pending')
        )
    conn.close()
    print(f'{args.date} #{args.index}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
