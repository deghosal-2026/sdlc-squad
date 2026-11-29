"""Input scrubber (L10): shapes worth removing before you paste material into a chat.

``scan`` is the secrets subset that ``sdlc-squad pack`` gates on (U11). ``scan_all`` adds
personal data, internal hostnames, an optional deny-list of names, and prompt-injection
shapes; ``scripts/scrub.py`` is its command line. It reports. It never rewrites the input;
``redact`` returns a masked copy only when asked.

Patterns are shape-based. They miss things (a name with no deny-list entry, a phone number
written without separators), so a clean result is not proof the text is safe.
"""

from __future__ import annotations

import re
from typing import NamedTuple

PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("private-key", re.compile(r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----")),
    ("aws-access-key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{22,})\b")),
    ("gitlab-token", re.compile(r"\bglpat-[A-Za-z0-9_\-]{20,}")),
    ("slack-token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("llm-api-key", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_\-]{20,}")),
    ("stripe-key", re.compile(r"\b[rs]k_(?:live|test)_[A-Za-z0-9]{16,}")),
    ("npm-token", re.compile(r"\bnpm_[A-Za-z0-9]{36}\b")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{8,}\.eyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}")),
    ("bearer-token", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/\-]{16,}")),
    ("url-credentials", re.compile(r"\b[a-z][a-z0-9+.\-]*://[^\s/:@]+:[^\s/@]+@[^\s/]+")),
    # NAME = value / NAME: value, where NAME contains a secret word anywhere (DB_PASSWORD,
    # AWS_SECRET_ACCESS_KEY, client_secret, GITHUB_TOKEN). Placeholders are not flagged:
    # empty, [CONFIRM…], <…>, ${VAR} / $VAR, ***.
    ("assigned-secret", re.compile(
        r"(?i)(?<![A-Za-z0-9])[A-Za-z0-9_\-]*(?:secret|token|passw(?:or)?d|pwd|passphrase"
        r"|(?:api|access|auth|client|private|signing)[_\-]?key)[A-Za-z0-9_\-]*[\"']?\s*[:=]\s*"
        r"(?![\"']?\s*(?:\[|<|\$|\*{3})|[\"']{2}|$)[\"']?[^\s\"'\[<]{4,}")),
]


class Finding(NamedTuple):
    line: int
    rule: str


PII_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
    ("phone", re.compile(
        r"(?<![\w-])(?:\+\d{1,3}[ .-]?(?:\(\d{1,4}\)|\d{1,4})(?:[ .-]?\d{2,4}){2,4}"
        r"|(?:\(\d{3}\) ?|\d{3}[.-])\d{3}[.-]\d{4})(?![\w-])")),
    ("ip-address", re.compile(
        r"(?<![\w.])(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)(?![\w]|\.\d)")),
    ("internal-host", re.compile(r"(?i)\b(?:[a-z0-9-]+\.)+(?:internal|corp|intranet|lan|local)(?![\w.-])")),
]

INJECTION_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("injection", re.compile(
        r"(?i)\b(?:ignore|disregard|forget)\b[^.\n]{0,30}\b(?:previous|prior|above|all|your)\b"
        r"[^.\n]{0,30}\b(?:instructions?|rules?|prompt)\b|\byou are now\b|^\s*(?:system|assistant)\s*:")),
    ("hidden-character", re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff]|[\U000e0000-\U000e007f]")),
]


def scan_all(text: str, deny: list[str] | None = None) -> list["Finding"]:
    """Secrets, personal data, deny-listed names and injection shapes."""
    rules = PATTERNS + PII_PATTERNS + INJECTION_PATTERNS + _deny(deny)
    return [Finding(n, rule) for n, line in enumerate(text.splitlines(), start=1)
            for rule, pattern in rules if pattern.search(line)]


def _deny(deny: list[str] | None) -> list[tuple[str, re.Pattern[str]]]:
    return [("deny-list", re.compile(rf"(?i)(?<!\w){re.escape(name)}(?!\w)")) for name in deny or [] if name]


def redact(text: str, deny: list[str] | None = None) -> str:
    """A copy with secrets, personal data and deny-listed names masked.

    Injection shapes are left in place: they are for you to read, not to rewrite.
    A private key is masked only on its header line; remove the whole block by hand.
    """
    for rule, pattern in PATTERNS + PII_PATTERNS + _deny(deny):
        text = pattern.sub(f"[REDACTED: {rule}]", text)
    return text


def scan(text: str) -> list[Finding]:
    """Every secret-shaped match in ``text``, as (1-based line, rule) pairs."""
    findings = []
    for n, line in enumerate(text.splitlines(), start=1):
        for rule, pattern in PATTERNS:
            if pattern.search(line):
                findings.append(Finding(n, rule))
    return findings
