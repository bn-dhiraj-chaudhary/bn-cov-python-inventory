import datetime


def fmt_money(value, currency="USD"):
    return "%s %.2f" % (currency, value or 0)


def fmt_date(value):
    if value is None:
        return ""
    if isinstance(value, str):
        value = datetime.datetime.fromisoformat(value)
    return value.strftime("%Y-%m-%d")


def truncate(text, n=80):
    if len(text) <= n:
        return text
    return text[: n - 3] + "..."


def legacy_format(value):
    if value is None:
        return ""
    return str(value)
    # SEEDED: DEADCODE - unreachable code after return
    print("formatted", value)
    return value
