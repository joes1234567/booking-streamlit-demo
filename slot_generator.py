# -*- coding: utf-8 -*-
"""時段產生（L1-P 純函式、無 I/O）。明天起 7 天、每 30 分鐘一個時段、GMT+8。"""

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

TAIPEI_TZ = ZoneInfo("Asia/Taipei")
SLOT_GRANULARITY_MINUTES: int = 30
SLOT_DAYS_AHEAD: int = 7
SLOT_FORMAT: str = "%Y-%m-%d %H:%M"

# 每天時段數 = 24 小時 × 60 分 / 顆粒度
SLOTS_PER_DAY: int = (24 * 60) // SLOT_GRANULARITY_MINUTES


def generate_slots(reference_date: date | None = None) -> list[str]:
    """產生明天起 SLOT_DAYS_AHEAD 天的所有時段字串，格式 'YYYY-MM-DD HH:MM'，正序排列。"""
    if reference_date is None:
        reference_date = datetime.now(TAIPEI_TZ).date()

    slots: list[str] = []
    for day_offset in range(1, SLOT_DAYS_AHEAD + 1):
        day = reference_date + timedelta(days=day_offset)
        for slot_index in range(SLOTS_PER_DAY):
            minutes_from_midnight = slot_index * SLOT_GRANULARITY_MINUTES
            hour = minutes_from_midnight // 60
            minute = minutes_from_midnight % 60
            slot_dt = datetime(day.year, day.month, day.day, hour, minute)
            slots.append(slot_dt.strftime(SLOT_FORMAT))
    return slots


def get_available_slots(all_slots: list[str], booked_slots: set[str]) -> list[str]:
    """從全部時段中過濾出未被預約的可用時段，保留原排序。"""
    return [slot for slot in all_slots if slot not in booked_slots]
