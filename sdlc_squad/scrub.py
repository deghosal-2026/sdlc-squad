"""Secret-shaped string detector: the gate `sdlc-squad pack` runs before it emits (U11).

This is the minimal secrets subset of L10's planned input scrubber (`scripts/scrub.py`,
docs/0.1.3-plans/02-enforcement.md). It only reports. It never rewrites text. When L10
lands, its token rules should reuse or replace these patterns, so there is one list.

Patterns are deliberately shape-based (prefixes and lengths), so they produce false
positives rather than misses. `pack --allow-findings` is the user's override.
"""

from __future__ import annotations

import re
from typing import NamedTuple

PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("private-key", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----")),
    ("aws-access-key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("github-token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{22,})\b")),
    ("slack-token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_\-]{8,}\.eyJ[A-Za-z0-9_\-]{8,}\.[A-Za-z0-9_\-]{8,}")),
    ("assigned-secret", re.compile(
        r"(?i)\b(?:api[_-]?key|secret|token|passw(?:or)?d|pwd|access[_-]?key)\b[\"']?\s*[:=]\s*"
        r"[\"']?[A-Za-z0-9/+_\-.]{12,}")),
]


class Finding(NamedTuple):
    line: int
    rule: str


def scan(text: str) -> list[Finding]:
    """Every secret-shaped match in ``text``, as (1-based line, rule) pairs."""
    findings = []
    for n, line in enumerate(text.splitlines(), start=1):
        for rule, pattern in PATTERNS:
            if pattern.search(line):
                findings.append(Finding(n, rule))
    return findings
