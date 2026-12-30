from versions import format_version, is_newer, parse_version


def test_parse():
    assert parse_version("1.10.2") == (1, 10, 2)
    assert format_version((1, 10, 2)) == "1.10.2"


def test_newer_simple():
    assert is_newer("2.0", "1.0")
    assert not is_newer("1.0", "1.0")


def test_double_digit_minor():
    assert is_newer("1.10.0", "1.9.0")
