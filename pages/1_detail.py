from datetime import date

import streamlit as st

from auth import require_login
from store import create_member, delete_member, get_member, init_db, update_member
from utils.date_utils import parse_date
from utils.ui import apply_mobile_styles, sidebar_nav


def _date_value(value: str | None):
    return parse_date(value) if value else None


def _form(defaults: dict) -> dict:
    st.text_input("名義名", key="name", value=defaults.get("name", ""))
    st.text_input("FCグループ", key="fc_group", value=defaults.get("fc_group", ""))
    st.text_input("好きなアーティスト", key="favorite_artist", value=defaults.get("favorite_artist", ""))
    st.text_input("会員番号", key="member_number", value=defaults.get("member_number", ""))
    st.text_input("メールアドレス", key="email", value=defaults.get("email", ""))
    st.text_input("パスワード", key="password", value=defaults.get("password", ""), type="password")
    st.text_input("電話番号", key="phone", value=defaults.get("phone", ""))
    st.text_area("住所", key="address", value=defaults.get("address", ""), height=90)

    birthday = st.date_input("生年月日", value=_date_value(defaults.get("birthday")), min_value=date(1900, 1, 1))
    join_date = st.date_input("入会日", value=_date_value(defaults.get("join_date")))
    renewal_date = st.date_input("更新日", value=_date_value(defaults.get("renewal_date")))
    st.text_area("メモ", key="memo", value=defaults.get("memo", ""), height=130)

    return {
        "name": st.session_state.name.strip(),
        "fc_group": st.session_state.fc_group.strip(),
        "favorite_artist": st.session_state.favorite_artist.strip(),
        "member_number": st.session_state.member_number.strip(),
        "email": st.session_state.email.strip(),
        "password": st.session_state.password,
        "phone": st.session_state.phone.strip(),
        "address": st.session_state.address.strip(),
        "birthday": birthday,
        "join_date": join_date,
        "renewal_date": renewal_date,
        "memo": st.session_state.memo.strip(),
    }


st.set_page_config(page_title="名義詳細", page_icon="📝", layout="centered")
apply_mobile_styles()
sidebar_nav()

if not require_login():
    st.stop()

init_db()
member_id = st.query_params.get("member_id")
member = get_member(int(member_id)) if member_id else None
is_edit = member is not None

st.title("名義詳細" if is_edit else "名義追加")

defaults = dict(member) if member else {}

with st.form("member_form"):
    data = _form(defaults)
    submitted = st.form_submit_button("保存", use_container_width=True, type="primary")

if submitted:
    if not data["name"] or not data["fc_group"]:
        st.error("名義名とFCグループは必須です。")
    else:
        if is_edit:
            update_member(int(member_id), data)
            st.success("保存しました。")
        else:
            new_id = create_member(data)
            st.query_params["member_id"] = str(new_id)
            st.success("登録しました。")
        st.rerun()

if is_edit:
    back_col, delete_col = st.columns(2)
    with back_col:
        if st.button("ダッシュボードへ戻る", use_container_width=True):
            st.switch_page("app.py")
    with delete_col:
        if st.button("削除", use_container_width=True):
            delete_member(int(member_id))
            st.success("削除しました。")
            st.switch_page("app.py")
else:
    if st.button("ダッシュボードへ戻る", use_container_width=True):
        st.switch_page("app.py")
