import pytest
import validators


@pytest.mark.parametrize(
    ("email", "expected"),
    [
        ("user@example.com", True),
        ("a@b.co", True),
        ("", False),
        ("user.example.com", False),
        ("user@@example.com", False),
        ("user@example", False),
        ("@example.com", False),
        ("user@test.com", False),
        ("user@sub.test.com", True),
        ("a@.com", True),
        ("A@TEST.COM", True),
    ],
)
def test_email_specification(email, expected):
    assert validators.is_valid_email(email) is expected


@pytest.mark.parametrize(
    ("password", "expected"),
    [
        ("", "weak"),
        ("abc1234", "weak"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("!!!!!!!!", "medium"),
        ("abcdefg1", "strong"),
        ("1234567a", "strong"),
    ],
)
def test_password_specification(password, expected):
    assert validators.password_strength(password) == expected
