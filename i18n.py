# -*- coding: utf-8 -*-
"""訊息常數（L0 純配置）。error_code 為英文短字串供測試比對，message 為繁中。"""

# error codes（供測試 assertion 直接比對）
ERROR_BOOKING_SLOT_CONFLICT = "slot_conflict"
ERROR_BOOKING_INVALID_NICKNAME = "invalid_nickname"
ERROR_BOOKING_NICKNAME_TOO_LONG = "nickname_too_long"
ERROR_BOOKING_NO_SLOT_SELECTED = "no_slot_selected"

# message keys（顯示給訪客的繁中字串）
MSG_BOOKING_SLOT_ALREADY_TAKEN = "此時段已被預約，請選擇其他時段。"
MSG_BOOKING_NICKNAME_REQUIRED = "請輸入暱稱（不可空白）。"
MSG_BOOKING_NICKNAME_MAX_LENGTH = "暱稱最多 50 個字元。"
MSG_BOOKING_PLEASE_SELECT_SLOT = "請先選擇一個可用時段。"
MSG_BOOKING_SUCCESS = "預約成功！"
MSG_BOOKING_NO_SLOTS_AVAILABLE = "目前無可用時段，請稍後再試。"
MSG_ADMIN_NO_BOOKINGS = "目前尚無任何預約紀錄。"
