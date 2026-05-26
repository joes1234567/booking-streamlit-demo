# -*- coding: utf-8 -*-
"""前台預約頁（L3 UI）。只做渲染 + 呼叫純邏輯，不含業務邏輯。policy-B：不顯示 booking_id、無取消入口。"""

import streamlit as st

import i18n
import slot_generator
from booking_service import create_booking, get_booked_slot_times
from db import init_db


@st.cache_resource
def get_connection():
    return init_db("bookings.db")


def main() -> None:
    st.set_page_config(page_title="匿名預約系統", page_icon="📅")
    st.title("匿名預約系統")

    conn = get_connection()

    all_slots = slot_generator.generate_slots()
    booked = get_booked_slot_times(conn)
    available = slot_generator.get_available_slots(all_slots, booked)

    no_slots = len(available) == 0
    if no_slots:
        st.warning(i18n.MSG_BOOKING_NO_SLOTS_AVAILABLE)

    selected_slot = st.selectbox(
        "選擇時段",
        options=available,
        index=0 if available else None,
        disabled=no_slots,
        placeholder="請選擇一個可用時段",
    )
    nickname = st.text_input("暱稱", max_chars=50, disabled=no_slots)

    if st.button("送出預約", disabled=no_slots):
        result = create_booking(conn, selected_slot or "", nickname)
        if result.success:
            st.success(i18n.MSG_BOOKING_SUCCESS)
            st.rerun()
        else:
            # message_key 已是繁中訊息字串（見 i18n 對應表 / .feature 合約），直接顯示
            st.error(result.message_key or "預約失敗。")


# Streamlit 直接執行整個腳本，無 __main__ guard
main()
