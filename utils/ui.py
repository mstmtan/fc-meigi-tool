import streamlit as st


def apply_mobile_styles() -> None:
    st.markdown(
        """
        <style>
        .block-container {
            max-width: 860px;
            padding: 1rem 0.85rem 5rem;
        }
        [data-testid="stSidebar"] {
            min-width: 15rem;
        }
        .fc-card {
            background: #ffffff;
            border: 1px solid #e5e7eb;
            border-left: 6px solid #94a3b8;
            border-radius: 8px;
            padding: 0.9rem;
            margin: 0.65rem 0;
            box-shadow: 0 1px 8px rgba(15, 23, 42, 0.05);
        }
        .fc-card.warning {
            border-left-color: #f59e0b;
            background: #fffbeb;
        }
        .fc-card.danger {
            border-left-color: #dc2626;
            background: #fef2f2;
        }
        .fc-card h3 {
            margin: 0 0 0.35rem;
            font-size: 1.05rem;
        }
        .fc-meta {
            color: #475569;
            font-size: 0.92rem;
            line-height: 1.7;
        }
        .metric-row {
            background: #ffffff;
            border: 1px solid #e5e7eb;
            border-radius: 8px;
            padding: 0.9rem;
            margin-bottom: 0.8rem;
        }
        .small-note {
            color: #64748b;
            font-size: 0.86rem;
        }
        div[data-testid="stButton"] > button {
            border-radius: 8px;
            min-height: 2.5rem;
        }
        @media (max-width: 640px) {
            .block-container {
                padding-left: 0.7rem;
                padding-right: 0.7rem;
            }
            h1 {
                font-size: 1.45rem !important;
            }
            h2 {
                font-size: 1.15rem !important;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def sidebar_nav() -> None:
    st.sidebar.page_link("app.py", label="ダッシュボード")
    st.sidebar.page_link("pages/1_detail.py", label="名義追加・詳細")
    st.sidebar.page_link("pages/2_list.py", label="名義一覧")
    st.sidebar.page_link("pages/3_results.py", label="当選歴管理")


def show_toast(message: str, icon: str = "✅") -> None:
    st.toast(message, icon=icon)
