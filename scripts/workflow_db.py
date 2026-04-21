#!/usr/bin/env python3
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS daily_runs (
  run_date TEXT PRIMARY KEY,
  target_time TEXT NOT NULL,
  status TEXT NOT NULL,
  delivered_at TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS shortlist_items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  run_date TEXT NOT NULL,
  item_index INTEGER NOT NULL,
  title TEXT NOT NULL,
  source_name TEXT NOT NULL,
  source_url TEXT NOT NULL,
  canonical_url TEXT NOT NULL,
  created_at TEXT NOT NULL,
  UNIQUE(run_date, item_index)
);

CREATE TABLE IF NOT EXISTS selections (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  run_date TEXT NOT NULL,
  item_index INTEGER NOT NULL,
  selected_at TEXT NOT NULL,
  publish_status TEXT NOT NULL DEFAULT 'pending',
  blogger_post_url TEXT,
  UNIQUE(run_date, item_index)
);
"""


def connect(db_path: str):
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: str) -> None:
    conn = connect(db_path)
    with conn:
        conn.executescript(SCHEMA)
    conn.close()
