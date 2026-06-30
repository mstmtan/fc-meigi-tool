import pandas as pd
import streamlit as st

from auth import require_login
from store import init_db, list_members, replace_members
from utils.ui import apply_mobile_styles, sidebar_nav


DISPLAY_COLUMNS = {
    "name": "名義名",
    "fc_group": "FCグループ",
    "favorite_artist": "好きなアーティスト",
    "member_number": "会員番号",
    "email": "メールアドレス",
    "phone": "電話番号",
    "renewal_date": "更新日",
}

IMPORT_COLUMNS = [
    "name",
    "fc_group",
    "favorite_artist",
    "member_number",
    "email",
    "password",
    "phone",
    "address",
    "birthday",
    "join_date",
    "renewal_date",
    "memo",
]


st.set_page_config(page_title="名義一覧", page_icon="📋", layout="wide")
apply_mobile_styles()
sidebar_nav()

if not require_login():
    st.stop()

init_db()
st.title("名義一覧")

members = [dict(member) for member in list_members()]
df = pd.DataFrame(members)

if df.empty:
    st.info("登録済みの名義はありません。")
else:
    display_df = df[list(DISPLAY_COLUMNS.keys())].rename(columns=DISPLAY_COLUMNS)
    st.dataframe(display_df, use_container_width=True, hide_index=True)

    st.subheader("詳細へ移動")
    selected_name = st.selectbox("名義を選択", df["name"].tolist())
    selected = df[df["name"] == selected_name].iloc[0]
    if st.button("選択した名義を開く", use_container_width=True):
        st.query_params["member_id"] = str(selected["id"])
        st.switch_page("pages/1_detail.py")

    export_df = df[IMPORT_COLUMNS]
    st.download_button(
        "CSVエクスポート",
        data=export_df.to_csv(index=False).encode("utf-8-sig"),
        file_name="fc_members.csv",
        mime="text/csv",
        use_container_width=True,
    )

st.subheader("CSVインポート（復元）")
uploaded = st.file_uploader("CSVファイルを選択", type=["csv"])
if uploaded:
    try:
        imported = pd.read_csv(uploaded).fillna("")
        missing = [column for column in ["name", "fc_group"] if column not in imported.columns]
        if missing:
            st.error("CSVに name と fc_group 列が必要です。")
        else:
            rows = imported.reindex(columns=IMPORT_COLUMNS, fill_value="").to_dict("records")
            if st.button("このCSVで復元する", type="primary", use_container_width=True):
                replace_members(rows)
                st.success("CSVから復元しました。")
                st.rerun()
    except Exception as exc:
        st.error(f"CSVの読み込みに失敗しました: {exc}")
