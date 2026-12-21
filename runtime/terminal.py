"""
terminal.py — TerminalGuard: pattern-based allow/deny checking for shell commands.

The guard is a pure, side-effect-free checker.  GovernanceEngine decides what to
do with the result (log, raise, etc.).

Matching tiers (most to least specific, applied in order):
  1. Exact string match
  2. Prefix match  — "git log --oneline" matches "git log --oneline -5"
  3. fnmatch       — handles wildcards like "sudo *" and "kill -9 *"
  4. Regex          — converts "**" → ".*" for patterns like "cat **/*.md"

Deny patterns are always evaluated before allow patterns.  If nothing matches,
execution_mode determines the default: "restricted" → deny, anything else → allow.

Compound commands ("a && b", "a; b", "a | b", newlines) are split into segments.
Every segment must pass on its own, so an allowed command cannot carry a
blocked one ("git status && rm -rf ~").  Deny patterns are also checked against
the whole command and each intact pipeline, so patterns that span a pipe
("curl * | bash") still match even when chained ("git status && curl * | bash").

In restricted mode, syntax that hides a second command or writes to files —
command substitution ($(...), backticks, <(...)) and redirection (>, <) — is
denied outright, because a pattern cannot safely vouch for it.
"""

import fnmatch
import re
from dataclasses import dataclass

from runtime.config import TerminalConfig


# Non-pipe operators that chain separate commands or pipelines. Longest first so "&&" wins over "&".
_CHAIN_SEPARATOR_RE = re.compile(r"\|\||&&|[;&\n]")

# Syntax that runs or writes something a pattern cannot see.
_UNSAFE_SYNTAX_RE = re.compile(r"\$\(|`|<\(|>\(|>|<")


# ── Types ─────────────────────────────────────────────────────────────────────

@dataclass
class MatchResult:
    allowed: bool
    matched_rule: str          # "allow" | "deny" | "unsafe_syntax" | "default_deny" | "default_allow"
    matched_pattern: str | None


# ── Guard ─────────────────────────────────────────────────────────────────────

class TerminalGuard:
    """Stateless command checker.  Thread-safe."""

    def __init__(self, config: TerminalConfig, execution_mode: str = "restricted") -> None:
        self._config = config
        self._execution_mode = execution_mode

    # ── Public API ────────────────────────────────────────────────────────────

    def check(self, command: str) -> MatchResult:
        """Return a MatchResult for the given command string."""
        raw = command.strip()
        cmd = self._normalize(command)

        # 1. Deny patterns win — checked against the whole command first,
        #    so patterns that span operators ("curl * | bash") still match.
        denied = self._first_deny(cmd)
        if denied:
            return MatchResult(allowed=False, matched_rule="deny", matched_pattern=denied)

        # 2. Split on non-pipe chain separators so pipe-spanning deny rules
        #    still match chained pipelines ("git status && curl x | bash"),
        #    then split each pipeline on "|" so every segment is checked.
        pipelines = [p for p in (self._normalize(s) for s in _CHAIN_SEPARATOR_RE.split(raw)) if p]
        segments: list[str] = []
        for pipe in pipelines:
            if pipe != cmd:
                denied = self._first_deny(pipe)
                if denied:
                    return MatchResult(allowed=False, matched_rule="deny", matched_pattern=denied)
            for part in pipe.split("|"):
                seg = self._normalize(part)
                if not seg:
                    continue
                segments.append(seg)
                if seg != pipe and seg != cmd:
                    denied = self._first_deny(seg)
                    if denied:
                        return MatchResult(allowed=False, matched_rule="deny", matched_pattern=denied)

        if self._execution_mode == "restricted":
            # 3. Hidden or file-writing syntax cannot be vouched for by a pattern.
            if _UNSAFE_SYNTAX_RE.search(raw):
                return MatchResult(allowed=False, matched_rule="unsafe_syntax", matched_pattern=None)

            # 4. Every segment must be allowed on its own.
            if not segments:
                return MatchResult(allowed=False, matched_rule="default_deny", matched_pattern=None)
            first_allow = None
            for seg in segments:
                allowed = self._first_allow(seg)
                if allowed is None:
                    return MatchResult(allowed=False, matched_rule="default_deny", matched_pattern=None)
                first_allow = first_allow or allowed
            return MatchResult(allowed=True, matched_rule="allow", matched_pattern=first_allow)

        # Non-restricted modes: an explicit allow is reported, anything else is default_allow.
        if len(segments) == 1:
            allowed = self._first_allow(segments[0])
            if allowed is not None:
                return MatchResult(allowed=True, matched_rule="allow", matched_pattern=allowed)
        return MatchResult(allowed=True, matched_rule="default_allow", matched_pattern=None)

    def _first_deny(self, cmd: str) -> str | None:
        for pattern in self._config.deny:
            if self._match_pattern(cmd, pattern):
                return pattern
        return None

    def _first_allow(self, cmd: str) -> str | None:
        for pattern in self._config.allow:
            if self._match_pattern(cmd, pattern):
                return pattern
        return None

    # ── Internals ─────────────────────────────────────────────────────────────

    @staticmethod
    def _normalize(command: str) -> str:
        """Strip edges and collapse internal whitespace."""
        return " ".join(command.split())

    @staticmethod
    def _match_pattern(command: str, pattern: str) -> bool:
        """
        Return True if command matches pattern using the four-tier strategy.

        Tier 1 — exact:   "git status" == "git status"
        Tier 2 — prefix:  "git log --oneline -5" starts with "git log --oneline "
        Tier 3 — fnmatch: "sudo apt install curl" matches "sudo *"
        Tier 4 — regex:   "cat docs/guide.md" matches "cat **/*.md"
        """
        pat = " ".join(pattern.split())   # normalise the pattern too

        # Tier 1: exact
        if command == pat:
            return True

        # Tier 2: prefix (pattern is a prefix of the command with a space boundary)
        if command.startswith(pat + " "):
            return True

        # Tier 3: fnmatch (handles *, ?, [...] — treats | as literal)
        if fnmatch.fnmatch(command, pat):
            return True

        # Tier 4: double-star regex conversion ("cat **/*.md" → r"cat (?:.*/)?[^ ]*\.md")
        if "**" in pat:
            # Split on "**", escape each segment, then rejoin.
            # The join uses (?:.*/)? so that ** can match ZERO path components,
            # allowing "cat **/*.md" to match both "cat README.md" (no directory)
            # and "cat docs/guide.md" (with a directory prefix).
            parts = pat.split("**")
            escaped_parts = [re.escape(p).replace(r"\*", r"[^ ]*") for p in parts]
            regex = r"(?:.*/?)?".join(escaped_parts)
            # Simplify (?:.*/?)?/ → (?:.*/)? to avoid requiring a literal slash
            # when ** immediately precedes a / in the pattern.
            regex = regex.replace(r"(?:.*/?)?/", r"(?:.*/)?")
            if re.fullmatch(regex, command):
                return True

        return False
