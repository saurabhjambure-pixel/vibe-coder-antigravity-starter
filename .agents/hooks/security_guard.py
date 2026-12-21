#!/usr/bin/env python3
"""
security_guard.py — Antigravity PreToolUse Lifecycle Hook

Intercepts agent tool execution calls (specifically `run_command`) and validates
the proposed command against the security policies defined in `antigravity.yaml`.

Adheres to Antigravity's Hook Protocol:
- Receives hook payload via STDIN (JSON)
- Evaluates command via runtime.governance.GovernanceEngine
- Emits decision payload via STDOUT (JSON):
    {"decision": "allow"} OR
    {"decision": "deny", "reason": "..."} OR
    {"decision": "ask", "reason": "..."}
"""

import json
import os
import re
import sys
from pathlib import Path

# Try to import from project runtime
REPO_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO_ROOT))

def fallback_check_command(command: str) -> tuple[bool, str | None]:
    """
    Zero-dependency regex fallback for deny rules if pyyaml is not yet installed.
    Guarantees baseline security out-of-the-box.
    """
    critical_deny_patterns = [
        r"rm\s+-rf\s+/",
        r"sudo\s+",
        r"curl.*\|\s*bash",
        r"mkfs",
        r"chmod\s+777",
        r"chown\s+",
        r"kill\s+-9\s+",
    ]
    for pattern in critical_deny_patterns:
        if re.search(pattern, command):
            return False, f"Command matched critical safety deny pattern: '{pattern}'"
    return True, None

def evaluate_command(command: str) -> dict:
    """Evaluate command and return Antigravity hook decision dict."""
    config_file = REPO_ROOT / "antigravity.yaml"

    try:
        from runtime.config import load_config
        from runtime.governance import GovernanceEngine
        from runtime.exceptions import PermissionDeniedError

        config = load_config(config_file)
        engine = GovernanceEngine(
            config=config,
            log_path=REPO_ROOT / ".agents" / "runtime.log",
            repo_root=REPO_ROOT,
        )
        try:
            engine.approve_terminal(command)
            return {"decision": "allow"}
        except PermissionDeniedError as e:
            return {
                "decision": "deny",
                "reason": str(e.reason or "Command denied by antigravity.yaml policy."),
            }
    except Exception as e:
        # If the runtime engine fails to load (e.g. missing pyyaml), fail closed:
        # hard-deny the critical patterns and ask the user about everything else.
        allowed, reason = fallback_check_command(command)
        if not allowed:
            return {"decision": "deny", "reason": reason}
        return {
            "decision": "ask",
            "reason": f"Security policy could not be loaded ({e}); please confirm this command.",
        }

def main():
    try:
        raw_input = sys.stdin.read()
        if not raw_input.strip():
            # If called with no stdin or in interactive test mode
            print(json.dumps({"decision": "allow"}))
            return

        payload = json.loads(raw_input)
        tool_call = payload.get("toolCall", {})
        tool_name = tool_call.get("name", "")
        args = tool_call.get("args", {})

        if tool_name == "run_command":
            cmd = args.get("CommandLine", "")
            decision = evaluate_command(cmd)
            print(json.dumps(decision))
            return

        # Default allow for non-command tools
        print(json.dumps({"decision": "allow"}))
    except Exception as err:
        # In case of unexpected parse error, ask user for confirmation safely
        print(json.dumps({
            "decision": "ask",
            "reason": f"Security hook encountered an error evaluating command: {err}"
        }))

if __name__ == "__main__":
    main()
