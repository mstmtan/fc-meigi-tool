import streamlit as st
from html import escape

from auth import require_login
from notifications import browser_renewal_notifications
from store import delete_member, init_db, list_members
from utils.date_utils import days_label, days_until, status_from_days
from utils.ui import apply_mobile_styles, sidebar_nav


st.set_page_config(page_title="FC名義管理", page_icon="🎫", layout="centered")
apply_mobile_styles()
sidebar_nav()

if not require_login():
    st.stop()

init_db()
st.title("FC名義管理")

members = list_members()
urgent_items = []

st.markdown(
    f"""
    <div class="metric-row">
        <strong>現在の名義数：{len(members)}名義</strong><br>
        <span class="small-note">更新期限が30日以内の名義は黄色、7日以内は赤色で表示します。</span>
    </div>
    """,
    unsafe_allow_html=True,
)

if st.button("＋ 名義追加", use_container_width=True, type="primary"):
    st.query_params.clear()
    st.switch_page("pages/1_detail.py")

if not members:
    st.info("まだ名義が登録されていません。「＋ 名義追加」から最初の名義を登録してください。")

for member in members:
    safe_name = escape(member["name"] or "")
    safe_fc_group = escape(member["fc_group"] or "-")
    safe_member_number = escape(member["member_number"] or "-")
    days = days_until(member["renewal_date"])
    status = status_from_days(days)
    label = days_label(days)
    if days is not None and days <= 7:
        urgent_items.append(
            {
                "id": str(member["id"]),
                "name": member["name"],
                "fc_group": member["fc_group"],
                "label": label,
            }
        )

    st.markdown(
        f"""
        <div class="fc-card {status}">
            <h3>{safe_name}</h3>
            <div class="fc-meta">
                FC：{safe_fc_group}<br>
                {label}<br>
                会員番号：{safe_member_number}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    detail_col, edit_col, delete_col = st.columns([2, 1, 1])
    with detail_col:
        if st.button("詳細", key=f"detail_{member['id']}", use_container_width=True):
            st.query_params["member_id"] = str(member["id"])
            st.switch_page("pages/1_detail.py")
    with edit_col:
        if st.button("編集", key=f"edit_{member['id']}", use_container_width=True):
            st.query_params["member_id"] = str(member["id"])
            st.query_params["mode"] = "edit"
            st.switch_page("pages/1_detail.py")
    with delete_col:
        if st.button("削除", key=f"delete_{member['id']}", use_container_width=True):
            delete_member(member["id"])
            st.success(f"{member['name']} を削除しました。")
            st.rerun()

browser_renewal_notifications(urgent_items)
