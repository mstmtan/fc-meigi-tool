import json

import streamlit.components.v1 as components


def browser_renewal_notifications(items: list[dict[str, str]]) -> None:
    """Show browser notifications for renewals within seven days.

    Streamlit itself does not provide native push notifications, so this helper
    injects a small browser-side script. It works while the app is open and keeps
    the implementation isolated for future PWA or LINE notification upgrades.
    """
    if not items:
        return

    payload = json.dumps(items, ensure_ascii=False)
    components.html(
        f"""
        <script>
        const renewals = {payload};
        const storageKey = "fc-renewal-notified-" + new Date().toISOString().slice(0, 10);

        function notifyRenewals() {{
            if (localStorage.getItem(storageKey)) return;
            renewals.forEach((item) => {{
                new Notification("FC更新期限が近い名義があります", {{
                    body: `${{item.name}} / ${{item.fc_group}} / ${{item.label}}`,
                    tag: `fc-renewal-${{item.id}}`
                }});
            }});
            localStorage.setItem(storageKey, "1");
        }}

        if ("Notification" in window) {{
            if (Notification.permission === "granted") {{
                notifyRenewals();
            }} else if (Notification.permission !== "denied") {{
                Notification.requestPermission().then((permission) => {{
                    if (permission === "granted") notifyRenewals();
                }});
            }}
        }}
        </script>
        """,
        height=0,
    )
