# -*- coding: utf-8 -*-
"""预约 CRUD + 冲突检测（L2 纯逻辑核心）。依赖注入 sqlite3.Connection，不依赖 streamlit。"""

import sqlite3
from dataclasses import dataclass
from typing import Optional

import i18n

NICKNAME_MAX_LENGTH: int = 50


@dataclass
class BookingResult:
    success: bool
    error_code: Optional[str] = None
    message_key: Optional[str] = None


@dataclass
class BookingRecord:
    id: int
    slot_time: str
    nickname: str
    created_at: str


def create_booking(
    conn: sqlite3.Connection,
    slot_time: str,
    nickname: str,
) -> BookingResult:
    """建立一筆预约。含暱稱验证、時段衝突雙層保護、失敗零变更。预期错误全以 BookingResult 回傳。"""
    if slot_time is None or slot_time.strip() == "":
        return BookingResult(
            success=False,
            error_code=i18n.ERROR_BOOKING_NO_SLOT_SELECTED,
            message_key=i18n.MSG_BOOKING_PLEASE_SELECT_SLOT,
        )

    trimmed = (nickname or "").strip()
    if trimmed == "":
        return BookingResult(
            success=False,
            error_code=i18n.ERROR_BOOKING_INVALID_NICKNAME,
            message_key=i18n.MSG_BOOKING_NICKNAME_REQUIRED,
        )
    if len(trimmed) > NICKNAME_MAX_LENGTH:
        return BookingResult(
            success=False,
            error_code=i18n.ERROR_BOOKING_NICKNAME_TOO_LONG,
            message_key=i18n.MSG_BOOKING_NICKNAME_MAX_LENGTH,
        )

    try:
        conn.execute("BEGIN IMMEDIATE;")
        existing = conn.execute(
            "SELECT 1 FROM booking WHERE slot_time = ? LIMIT 1;",
            (slot_time,),
        ).fetchone()
        if existing is not None:
            conn.execute("ROLLBACK;")
            return BookingResult(
                success=False,
                error_code=i18n.ERROR_BOOKING_SLOT_CONFLICT,
                message_key=i18n.MSG_BOOKING_SLOT_ALREADY_TAKEN,
            )
        conn.execute(
            "INSERT INTO booking (slot_time, nickname) VALUES (?, ?);",
            (slot_time, trimmed),
        )
        conn.execute("COMMIT;")
        return BookingResult(success=True)
    except sqlite3.IntegrityError:
        # UNIQUE(slot_time) 最後防線：並發下第二筆 INSERT 觸發
        conn.execute("ROLLBACK;")
        return BookingResult(
            success=False,
            error_code=i18n.ERROR_BOOKING_SLOT_CONFLICT,
            message_key=i18n.MSG_BOOKING_SLOT_ALREADY_TAKEN,
        )
    except sqlite3.Error:
        # 其他資料庫錯誤同樣保證 rollback、零变更
        conn.execute("ROLLBACK;")
        raise


def get_all_bookings(conn: sqlite3.Connection) -> list[BookingRecord]:
    """取得所有预约紀錄，按 slot_time 正序。無資料回傳空列表。"""
    rows = conn.execute(
        "SELECT id, slot_time, nickname, created_at FROM booking ORDER BY slot_time ASC;"
    ).fetchall()
    return [
        BookingRecord(
            id=row["id"],
            slot_time=row["slot_time"],
            nickname=row["nickname"],
            created_at=row["created_at"],
        )
        for row in rows
    ]


def get_booked_slot_times(conn: sqlite3.Connection) -> set[str]:
    """取得所有已预约的 slot_time 集合，供 slot_generator 过濾。"""
    rows = conn.execute("SELECT slot_time FROM booking;").fetchall()
    return {row["slot_time"] for row in rows}


def count_bookings(conn: sqlite3.Connection) -> int:
    """回傳预约總數，>=0。"""
    row = conn.execute("SELECT COUNT(*) AS n FROM booking;").fetchone()
    return int(row["n"])
