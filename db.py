# -*- coding: utf-8 -*-
"""SQLite 初始化與連線（L3 I/O 邊界）。schema 見 sdd §3。"""

import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS booking (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    slot_time   TEXT    NOT NULL,
    nickname    TEXT    NOT NULL,
    created_at  TEXT    NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%S', 'now', 'localtime')),
    UNIQUE (slot_time)
);
"""


def init_db(db_path: str = "bookings.db") -> sqlite3.Connection:
    """開啟連線、建表、回傳 connection。

    isolation_level=None 讓我們手動以 BEGIN IMMEDIATE 管理 transaction（見 booking_service）。
    WAL 模式在單進程下提供寫鎖以防 race condition。
    """
    conn = sqlite3.connect(db_path, isolation_level=None, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    if db_path != ":memory:":
        conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute(SCHEMA)
    return conn
