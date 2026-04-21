#!/usr/bin/env python3
import argparse
from datetime import datetime
from workflow_db import connect, init_db


def main() -> int:
    parser = argparse.ArgumentParser(description='Resolve whether a date needs catch-up execution')
    parser.add_argument('--db', required=True)
    parser.add_argument('--date', required=True)
    args = parser.parse_args()

    init_db(args.db)
    conn = connect(args.db)
    run = conn.execute('SELECT run_date, status, delivered_at FROM daily_runs WHERE run_date = ?', (args.date,)).fetchone()
    conn.close()

    if not run:
        print('missing')
        return 0
    if run['status'] in ('pending', 'shortlisted') and not run['delivered_at']:
        print('needs-delivery')
        return 0
    print('ok')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
