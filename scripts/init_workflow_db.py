#!/usr/bin/env python3
import argparse
from workflow_db import init_db


def main() -> int:
    parser = argparse.ArgumentParser(description='Initialize the auto-blog workflow database')
    parser.add_argument('--db', required=True)
    args = parser.parse_args()
    init_db(args.db)
    print(args.db)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
