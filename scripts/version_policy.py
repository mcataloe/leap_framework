"""Portable numeric version choices and exact-event decision validation."""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass


BUMPS = ("skip", "patch", "minor", "major")
SHA = re.compile(r"[0-9a-f]{40}")


@dataclass(frozen=True)
class Scope:
    repository: str
    ref: str
    before: str
    after: str
    unit: str
    policy: str


@dataclass(frozen=True)
class Decision:
    scope: Scope
    bump: str
    reason: str
    evidence: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.bump not in BUMPS or not self.reason.strip() or not self.evidence:
            raise ValueError("a decision requires a recognized bump, reason, and evidence")
        if any(not isinstance(item, str) or not item.strip() for item in self.evidence):
            raise ValueError("evidence references must be nonempty")


def choose(scope: Scope, findings: Iterable[Decision], *, unresolved: bool = False) -> Decision | None:
    """Return the highest supported finding for this unit, or hold an unresolved event."""
    relevant = [finding for finding in findings if finding.scope == scope]
    if unresolved or not relevant:
        return None
    return max(relevant, key=lambda finding: BUMPS.index(finding.bump))


def override(
    supported: Decision, proposed: Decision, *, actor: str, owners: frozenset[str],
    allowed: frozenset[str],
) -> Decision:
    """The caller supplies authenticated actor and policy data from the project."""
    if proposed.scope != supported.scope or actor not in owners or proposed.bump not in allowed:
        raise ValueError("override is stale, unauthorized, or outside the active policy")
    if BUMPS.index(proposed.bump) < BUMPS.index(supported.bump):
        raise ValueError("override would understate the supported change")
    return proposed


def advance(parts: tuple[int, int, int], bump: str) -> tuple[int, int, int]:
    major, minor, patch = parts
    if bump == "major":
        return major + 1, 0, 0
    if bump == "minor":
        return major, minor + 1, 0
    if bump == "patch":
        return major, minor, patch + 1
    raise ValueError("numeric advance requires major, minor, or patch")
