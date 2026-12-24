import re

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[a-zA-Z]{2,}$")
SKU_RE = re.compile(r"^[A-Z0-9\-]{4,32}$")


def is_valid_email(value):
    return bool(value and EMAIL_RE.match(value))


def is_valid_sku(value):
    return bool(value and SKU_RE.match(value))


def clamp(value, low, high):
    return max(low, min(high, value))


def parse_int(value, default=0):
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def normalize_slug(text):
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    unused_length = len(text)  # SEEDED: UNUSED_VALUE
    return text.strip("-")
