from __future__ import annotations

from datetime import date, datetime
from typing import Any, Iterable

import streamlit as st

from auth import restore_supabase_session


MEMBER_COLUMNS = [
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


def _client():
    client = restore_supabase_session()
    if not client:
        raise RuntimeError("Supabaseが設定されていません。")
    return client


def _user_id() -> str:
    user_id = st.session_state.get("user_id")
    if not user_id:
        raise RuntimeError("ログインしてください。")
    return str(user_id)


def _to_iso(value: Any) -> str:
    if value in (None, ""):
        return ""
    if isinstance(value, (date, datetime)):
        return value.isoformat()[:10]
    return str(value)


def init_db() -> None:
    return None


def list_members() -> list[dict[str, Any]]:
    response = (
        _client()
        .table("members")
        .select("*")
        .eq("user_id", _user_id())
        .order("renewal_date")
        .order("id", desc=True)
        .execute()
    )
    return response.data or []


def get_member(member_id: int) -> dict[str, Any] | None:
    response = (
        _client()
        .table("members")
        .select("*")
        .eq("user_id", _user_id())
        .eq("id", member_id)
        .maybe_single()
        .execute()
    )
    return response.data


def create_member(data: dict[str, Any]) -> int:
    payload = {column: _to_iso(data.get(column, "")) for column in MEMBER_COLUMNS}
    payload["user_id"] = _user_id()
    response = _client().table("members").insert(payload).execute()
    return int(response.data[0]["id"])


def update_member(member_id: int, data: dict[str, Any]) -> None:
    payload = {column: _to_iso(data.get(column, "")) for column in MEMBER_COLUMNS}
    (
        _client()
        .table("members")
        .update(payload)
        .eq("user_id", _user_id())
        .eq("id", member_id)
        .execute()
    )


def delete_member(member_id: int) -> None:
    client = _client()
    user_id = _user_id()
    client.table("results").delete().eq("user_id", user_id).eq("member_id", member_id).execute()
    client.table("members").delete().eq("user_id", user_id).eq("id", member_id).execute()


def list_events() -> list[dict[str, Any]]:
    response = _client().table("events").select("*").eq("user_id", _user_id()).order("id").execute()
    return response.data or []


def create_event(name: str) -> int:
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("公演名を入力してください。")
    payload = {"user_id": _user_id(), "name": clean_name}
    response = _client().table("events").upsert(payload, on_conflict="user_id,name").execute()
    return int(response.data[0]["id"])


def delete_event(event_id: int) -> None:
    client = _client()
    user_id = _user_id()
    client.table("results").delete().eq("user_id", user_id).eq("event_id", event_id).execute()
    client.table("events").delete().eq("user_id", user_id).eq("id", event_id).execute()


def list_results() -> list[dict[str, Any]]:
    response = _client().table("results").select("*").eq("user_id", _user_id()).execute()
    return response.data or []


def save_results(rows: Iterable[dict[str, Any]]) -> None:
    payload = []
    user_id = _user_id()
    for row in rows:
        payload.append(
            {
                "user_id": user_id,
                "member_id": row["member_id"],
                "event_id": row["event_id"],
                "result": row.get("result", ""),
            }
        )
    if payload:
        _client().table("results").upsert(payload, on_conflict="user_id,member_id,event_id").execute()


def replace_members(rows: list[dict[str, Any]]) -> None:
    client = _client()
    user_id = _user_id()
    client.table("results").delete().eq("user_id", user_id).execute()
    client.table("members").delete().eq("user_id", user_id).execute()
    payload = []
    for row in rows:
        item = {column: _to_iso(row.get(column, "")) for column in MEMBER_COLUMNS}
        item["user_id"] = user_id
        payload.append(item)
    if payload:
        client.table("members").insert(payload).execute()
