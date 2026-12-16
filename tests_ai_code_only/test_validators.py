import pytest
import validators


@pytest.mark.parametrize("email", ["", "user", "user.test.com"])
def test_is_valid_email_without_at_sign_returns_false(email):
    assert validators.is_valid_email(email) is False


@pytest.mark.parametrize("email", ["user@test.com", "@test.com"])
def test_is_valid_email_ending_with_test_domain_returns_false(email):
    assert validators.is_valid_email(email) is False


@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "user@sub.test.com",
        "user@Test.com",
        "user@@example.com",
    ],
)
def test_is_valid_email_with_at_sign_and_other_suffix_returns_true(email):
    assert validators.is_valid_email(email) is True
