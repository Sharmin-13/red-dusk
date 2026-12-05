from main import parse_float, parse_num, parse_signed


def test_parse_digits_and_grouping():
    assert parse_num("۱٬۲۳۴") == 1234
    assert parse_num("1,234") == 1234
    assert parse_num("1.234") == 1234
    assert parse_num("١٢٣") == 123


def test_parse_decimal_without_turning_it_into_tenfold_value():
    assert parse_float("1.5") == 1.5
    assert parse_float("۱٫۵") == 1.5
    assert parse_num("1.5") is None


def test_parse_rejects_numbers_outside_finite_float_range():
    assert parse_float("1e10000") is None
    assert parse_float("-1e10000") is None
    assert parse_num("1e10000") is None


def test_parse_signed_modes():
    assert parse_signed("+10%") == (10.0, "pct")
    assert parse_signed("-500") == (-500.0, "rel")
    assert parse_signed("250") == (250.0, "abs")
