import re
from typing import Tuple


NFT_PREFIXES = (
    "add rule",
    "insert rule",
    "replace rule",
)

DANGEROUS_TOKENS = {
    "flush ruleset",
    "delete table",
    "delete chain",
    "drop table",
    "destroy",
    "rm -rf",
    ";",
    "&&",
    "||",
}


def validate_rule(rule: str) -> Tuple[bool, str]:
    normalized = " ".join(rule.split()).strip().lower()

    if not normalized:
        return False, "Empty rule."

    if any(token in normalized for token in DANGEROUS_TOKENS):
        return False, "Rule contains dangerous shell or destructive tokens."

    if not normalized.startswith(NFT_PREFIXES):
        return False, "Rule should start with an nftables rule command such as 'add rule'."

    if len(rule) > 500:
        return False, "Rule is unexpectedly long."

    if re.search(r"\b(table|chain)\b", normalized) and normalized.startswith("add rule"):
        # This is okay; keeping parser simple.
        pass

    return True, "Basic validation passed."
