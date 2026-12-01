import re
import pytest

# Patterns based on processor/vector.yaml
REDACTION_RULES = {
    "api_key": {
        "pattern": r'AKIA[A-Z0-9]{16}',
        "replacement": "********"
    },
    "stripe_key": {
        "pattern": r'sk_live_[a-zA-Z0-9]{20,}',
        "replacement": "sk_live_********"
    },
    "db_password": {
        "pattern": r'postgresql://.*:(.*)@',
        "replacement": "postgresql://.*:********@"
    },
    "email": {
        "pattern": r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        "replacement": "[EMAIL_REDACTED]"
    },
    "session_id": {
        "pattern": r'Session: [a-f0-9]{32}',
        "replacement": "Session: [SESSION_REDACTED]"
    },
    "user_name": {
        "pattern": r'User [A-Z][a-z]+ [A-Z][a-z]+',
        "replacement": "User [NAME_REDACTED]"
    },
    "customer": {
        "pattern": r'customer: [a-zA-Z0-9_]+',
        "replacement": "customer: [REDACTED]"
    }
}

def apply_redaction(text):
    for _, rule in REDACTION_RULES.items():
        text = re.sub(rule["pattern"], rule["replacement"], text)
    return text

@pytest.mark.parametrize("input_text, expected_output", [
    ("Accessing with AKIA1234567890123456", "Accessing with ********"),
    ("Stripe key: sk_live_abcdefghijklmnopqrstuvwxyz12345", "Stripe key: sk_live_********"),
    ("Conn: postgresql://user:password123@host:5432", "Conn: postgresql://.*:********@host:5432"),
    ("Contact user@example.com", "Contact [EMAIL_REDACTED]"),
    ("Session: 0123456789abcdef0123456789abcdef", "Session: [SESSION_REDACTED]"),
    ("Log for User John Doe", "Log for User [NAME_REDACTED]"),
    ("customer: acme_corp_123", "customer: [REDACTED]")
])
def test_redaction_patterns(input_text, expected_output):
    assert apply_redaction(input_text) == expected_output
