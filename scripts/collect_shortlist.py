#!/usr/bin/env python3
import argparse
from datetime import datetime
from workflow_db import connect, init_db
from workflow_config import load_config
from source_fetchers import collect_candidates


def main() -> int:
    parser = argparse.ArgumentParser(description='Create a placeholder shortlist for a given date')
    parser.add_argument('--db', required=True)
    parser.add_argument('--date', required=True)
    parser.add_argument('--target-time', default='07:00 Asia/Seoul')
    parser.add_argument('--config')
    args = parser.parse_args()

    init_db(args.db)
    conn = connect(args.db)
    now = datetime.utcnow().isoformat()
    config = load_config(args.config) if args.config else {}
    candidates = collect_candidates(config)
    with conn:
        conn.execute(
            'INSERT OR IGNORE INTO daily_runs(run_date, target_time, status, created_at, updated_at) VALUES (?, ?, ?, ?, ?)',
            (args.date, args.target_time, 'shortlisted', now, now)
        )
        for idx, item in enumerate(candidates, start=1):
            conn.execute(
                'INSERT OR REPLACE INTO shortlist_items(run_date, item_index, title, source_name, source_url, canonical_url, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)',
                (args.date, idx, item['title'], item['source_name'], item['source_url'], item['canonical_url'], now)
            )
    conn.close()
    print(args.date)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
