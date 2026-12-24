from app.utils.validators import is_valid_email, is_valid_sku, clamp, parse_int, normalize_slug
from app.utils.formatting import fmt_money, truncate, fmt_date
from app.utils.security import hash_password, verify_password


def test_email():
    assert is_valid_email("a@b.com")
    assert not is_valid_email("nope")


def test_sku():
    assert is_valid_sku("ABC-1234")
    assert not is_valid_sku("a")


def test_clamp():
    assert clamp(10, 0, 5) == 5


def test_parse_int():
    assert parse_int("x", 3) == 3


def test_slug():
    assert normalize_slug(" Hello World ") == "hello-world"


def test_money():
    assert fmt_money(3) == "USD 3.00"


def test_truncate():
    assert truncate("a" * 100, 10).endswith("...")


def test_fmt_date():
    assert fmt_date(None) == ""


def test_password_roundtrip():
    assert verify_password("x", hash_password("x"))
