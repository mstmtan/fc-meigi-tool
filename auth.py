from __future__ import annotations

import streamlit as st


def _secret(name: str, default: str = "") -> str:
    try:
        return str(st.secrets.get(name, default))
    except Exception:
        return default


def supabase_configured() -> bool:
    return bool(_secret("SUPABASE_URL") and _secret("SUPABASE_ANON_KEY"))


@st.cache_resource
def get_supabase_client():
    if not supabase_configured():
        return None
    from supabase import create_client

    return create_client(_secret("SUPABASE_URL"), _secret("SUPABASE_ANON_KEY"))


def _remember_session(response) -> None:
    session = response.session
    user = response.user
    st.session_state["access_token"] = session.access_token
    st.session_state["refresh_token"] = session.refresh_token
    st.session_state["user_id"] = user.id
    st.session_state["user_email"] = user.email


def restore_supabase_session():
    client = get_supabase_client()
    if not client:
        return None
    access_token = st.session_state.get("access_token")
    refresh_token = st.session_state.get("refresh_token")
    if access_token and refresh_token:
        client.auth.set_session(access_token, refresh_token)
    return client


def require_login() -> bool:
    if not supabase_configured():
        st.info("現在はローカル保存モードです。Supabase設定を追加するとログイン画面に切り替わります。")
        return True

    if st.session_state.get("user_id"):
        restore_supabase_session()
        with st.sidebar:
            st.caption(f"ログイン中: {st.session_state.get('user_email', '')}")
            if st.button("ログアウト", use_container_width=True):
                client = get_supabase_client()
                if client:
                    client.auth.sign_out()
                for key in ["access_token", "refresh_token", "user_id", "user_email"]:
                    st.session_state.pop(key, None)
                st.rerun()
        return True

    st.title("ログイン")
    tab_login, tab_signup = st.tabs(["ログイン", "新規登録"])

    with tab_login:
        with st.form("login_form"):
            email = st.text_input("メールアドレス")
            password = st.text_input("パスワード", type="password")
            submitted = st.form_submit_button("ログイン", use_container_width=True, type="primary")
        if submitted:
            try:
                client = get_supabase_client()
                response = client.auth.sign_in_with_password({"email": email, "password": password})
                _remember_session(response)
                st.rerun()
            except Exception as exc:
                st.error(f"ログインできませんでした: {exc}")

    with tab_signup:
        with st.form("signup_form"):
            email = st.text_input("登録メールアドレス")
            password = st.text_input("登録パスワード", type="password")
            submitted = st.form_submit_button("新規登録", use_container_width=True)
        if submitted:
            try:
                client = get_supabase_client()
                response = client.auth.sign_up({"email": email, "password": password})
                if response.session:
                    _remember_session(response)
                    st.rerun()
                else:
                    st.success("確認メールを送信しました。メールのリンクを開いてからログインしてください。")
            except Exception as exc:
                st.error(f"登録できませんでした: {exc}")

    return False
