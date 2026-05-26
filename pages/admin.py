# -*- coding: utf-8 -*-
# 安全提醒：此頁面僅靠 URL obscurity（/admin 路徑）保護，不是真實存取控制。
# 知道網址即可存取。若未來需真正限制，需加 st.secrets 密碼驗證或 Streamlit Cloud viewer restriction。
"""後台管理頁（L3 UI）。唯讀預約清單、無刪除 UI（sdd §4、policy-B）。"""

import streamlit as st

import i18n
from booking_service import get_all_bookings
from db import init_db


@st.cache_resource
def get_connection():
    return init_db("bookings.db")


def main() -> None:
    st.set_page_config(page_title="預約管理後台", page_icon="🗂️")
    st.title("預約管理後台")

    conn = get_connection()
    bookings = get_all_bookings(conn)

    if not bookings:
        st.info(i18n.MSG_ADMIN_NO_BOOKINGS)
        return

    rows = [
        {
            "序號": index + 1,
            "時段": record.slot_time,
            "暱稱": record.nickname,
            "建立時間": record.created_at,
        }
        for index, record in enumerate(bookings)
    ]
    st.write(f"共 {len(bookings)} 筆預約")
    st.dataframe(rows, use_container_width=True, hide_index=True)


# Streamlit 直接執行整個腳本，無 __main__ guard
main()
