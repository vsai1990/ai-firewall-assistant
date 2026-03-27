from app.services.validator import validate_rule


def test_valid_rule_passes():
    ok, message = validate_rule("add rule inet filter input tcp dport 22 ct state new accept")
    assert ok is True
    assert "passed" in message.lower()


def test_dangerous_rule_fails():
    ok, message = validate_rule("flush ruleset")
    assert ok is False
    assert "dangerous" in message.lower()
