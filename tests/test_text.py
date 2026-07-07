from proedit.text import truncate


def test_truncate_long_text_adds_ellipsis():
    assert truncate("Hello, world!", 8) == "Hello, ..."


def test_truncate_text_within_limit_is_unchanged():
    assert truncate("Hi", 8) == "Hi"


def test_truncate_text_exactly_at_limit_is_unchanged():
    assert truncate("Hello", 5) == "Hello"
