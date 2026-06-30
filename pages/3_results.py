import pandas as pd
import streamlit as st

from auth import require_login
from store import (
    create_event,
    delete_event,
    init_db,
    list_events,
    list_members,
    list_results,
    save_results,
)
from utils.ui import apply_mobile_styles, sidebar_nav


RESULT_OPTIONS = ["", "○", "×", "申込中", "未申込"]


st.set_page_config(page_title="当選歴管理", page_icon="🏆", layout="wide")
apply_mobile_styles()
sidebar_nav()

if not require_login():
    st.stop()

init_db()
st.title("当選歴管理")

members = list_members()
events = list_events()
results = list_results()

add_col, delete_col = st.columns(2)
with add_col:
    with st.form("add_event"):
        event_name = st.text_input("公演名を追加")
        if st.form_submit_button("列を追加", use_container_width=True, type="primary"):
            try:
                create_event(event_name)
                st.success("公演を追加しました。")
                st.rerun()
            except ValueError as exc:
                st.error(str(exc))
with delete_col:
    if events:
        event_map = {event["name"]: event["id"] for event in events}
        selected_event = st.selectbox("削除する公演", list(event_map.keys()))
        if st.button("列を削除", use_container_width=True):
            delete_event(event_map[selected_event])
            st.success("公演を削除しました。")
            st.rerun()

if not members:
    st.info("先に名義を登録してください。")
elif not events:
    st.info("公演名を追加すると、Excelのような当落表を編集できます。")
else:
    result_map = {(row["member_id"], row["event_id"]): row["result"] for row in results}
    data = []
    member_ids = []

    for member in members:
        row = {"名義名": member["name"]}
        member_ids.append(member["id"])
        for event in events:
            row[event["name"]] = result_map.get((member["id"], event["id"]), "")
        data.append(row)

    df = pd.DataFrame(data)
    column_config = {
        event["name"]: st.column_config.SelectboxColumn(
            event["name"],
            options=RESULT_OPTIONS,
            required=False,
        )
        for event in events
    }
    column_config["名義名"] = st.column_config.TextColumn("名義名", disabled=True)

    edited = st.data_editor(
        df,
        hide_index=True,
        use_container_width=True,
        column_config=column_config,
        disabled=["名義名"],
        key="results_editor",
    )

    if st.button("当選歴を保存", use_container_width=True, type="primary"):
        rows = []
        event_ids = {event["name"]: event["id"] for event in events}
        for index, edited_row in edited.iterrows():
            member_id = member_ids[index]
            for event_name, event_id in event_ids.items():
                rows.append(
                    {
                        "member_id": member_id,
                        "event_id": event_id,
                        "result": edited_row.get(event_name, ""),
                    }
                )
        save_results(rows)
        st.success("当選歴を保存しました。")
