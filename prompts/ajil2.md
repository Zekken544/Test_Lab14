Copying introduced missing indentation and Markdown email links.
ChatGPT restored Python formatting and plain email strings.
The assertions were preserved.]633;E;printf '\\n## Specification-based tests\\n\\n';a53ea991-75e9-42cf-91f5-9161218aa55d]633;C
## Specification-based tests

AI: ChatGPT (Codex)
Date: 2026-12-16

Context: The complete validators.py specification and implementation were supplied in the chat.
The assistant generated tests against the written specification.

### Generated test code

```python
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

```
