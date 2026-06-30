from datetime import date, datetime


def parse_date(value: str | None) -> date | None:
    if not value:
        return None
    try:
        return datetime.strptime(str(value), "%Y-%m-%d").date()
    except ValueError:
        return None


def days_until(value: str | None) -> int | None:
    renewal = parse_date(value)
    if renewal is None:
        return None
    return (renewal - date.today()).days


def status_from_days(days: int | None) -> str:
    if days is None:
        return "normal"
    if days <= 7:
        return "danger"
    if days <= 30:
        return "warning"
    return "normal"


def days_label(days: int | None) -> str:
    if days is None:
        return "更新日未設定"
    if days < 0:
        return f"更新期限から{abs(days)}日経過"
    return f"更新まで{days}日"
