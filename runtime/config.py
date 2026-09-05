"""
config.py — Loads and parses antigravity.yaml into typed dataclasses.

Usage:
    from runtime.config import load_config
    from pathlib import Path

    config = load_config(Path("antigravity.yaml"))
    print(config.runtime.execution_mode)   # "restricted"
    print(config.permissions.terminal.allow)
"""

import os
import sys
from dataclasses import dataclass, field
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

from runtime.exceptions import ConfigLoadError


import json

def _parse_yaml_fallback(content: str) -> dict | list:
    """Minimal zero-dependency YAML subset parser for antigravity.yaml."""
    clean_lines = []
    for raw_line in content.splitlines():
        line = raw_line.rstrip()
        in_quotes = False
        clean_chars = []
        for ch in line:
            if ch in ('"', "'"):
                in_quotes = not in_quotes
            elif ch == '#' and not in_quotes:
                break
            clean_chars.append(ch)
        stripped_line = "".join(clean_chars).rstrip()
        if stripped_line.strip():
            clean_lines.append((len(stripped_line) - len(stripped_line.lstrip()), stripped_line.strip()))

    if not clean_lines:
        return {}

    first_indent, first_line = clean_lines[0]
    if first_line.startswith("- "):
        # Top-level list
        return [line[2:].strip().strip('"').strip("'") for _, line in clean_lines if line.startswith("- ")]

    root: dict = {}
    stack: list[tuple[int, dict | list]] = [(-1, root)]
    current_key = None

    multiline_key = None
    multiline_folded = True
    multiline_indent = None
    multiline_lines = []
    multiline_parent = None

    for indent, stripped in clean_lines:
        if multiline_key is not None:
            if multiline_indent is None:
                multiline_indent = indent
            if indent >= multiline_indent:
                multiline_lines.append(stripped)
                continue
            else:
                joined = (" ".join(multiline_lines) if multiline_folded else "\n".join(multiline_lines)).strip()
                if isinstance(multiline_parent, dict):
                    multiline_parent[multiline_key] = joined
                multiline_key = None
                multiline_lines = []
                multiline_indent = None

        while len(stack) > 1 and indent <= stack[-1][0]:
            stack.pop()

        parent_indent, parent_container = stack[-1]

        if stripped.startswith("- "):
            val = stripped[2:].strip().strip('"').strip("'")
            if isinstance(parent_container, list):
                parent_container.append(val)
            elif isinstance(parent_container, dict):
                if not parent_container and len(stack) > 1 and current_key:
                    grandparent = stack[-2][1]
                    new_list = [val]
                    if isinstance(grandparent, dict):
                        grandparent[current_key] = new_list
                    stack[-1] = (parent_indent, new_list)
                elif current_key:
                    new_list = [val]
                    parent_container[current_key] = new_list
                    stack.append((indent, new_list))
        elif ":" in stripped:
            k, _, v = stripped.partition(":")
            k = k.strip().strip('"').strip("'")
            v = v.strip()

            if v in (">", ">-", "|", "|-"):
                multiline_key = k
                multiline_folded = v.startswith(">")
                multiline_lines = []
                multiline_indent = None
                multiline_parent = parent_container
                current_key = k
            elif not v:
                new_dict: dict = {}
                if isinstance(parent_container, dict):
                    parent_container[k] = new_dict
                stack.append((indent, new_dict))
                current_key = k
            else:
                if v.startswith("[") and v.endswith("]"):
                    try:
                        val = json.loads(v)
                    except Exception:
                        items = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
                        val = items
                elif v.startswith("[") and not v.endswith("]"):
                    raise ValueError(f"YAML parse error: unclosed flow sequence '{v}'")
                elif ":" in v:
                    raise ValueError(f"YAML parse error: invalid syntax '{v}'")
                else:
                    val_str = v.strip('"').strip("'")
                    lowered = val_str.lower()
                    if lowered == "true":
                        val = True
                    elif lowered == "false":
                        val = False
                    elif val_str.isdigit():
                        val = int(val_str)
                    else:
                        val = val_str

                if isinstance(parent_container, dict):
                    parent_container[k] = val
                current_key = k
        else:
            raise ValueError(f"YAML parse error: unexpected token '{stripped}'")

    if multiline_key is not None and isinstance(multiline_parent, dict):
        joined = (" ".join(multiline_lines) if multiline_folded else "\n".join(multiline_lines)).strip()
        multiline_parent[multiline_key] = joined

    return root


# ── Dataclasses ───────────────────────────────────────────────────────────────

@dataclass
class RuntimeMeta:
    version: str
    execution_mode: str  # "restricted" | "open"


@dataclass
class TerminalConfig:
    allow: list[str] = field(default_factory=list)
    deny: list[str] = field(default_factory=list)


@dataclass
class FilesystemConfig:
    read_only: list[str] = field(default_factory=list)
    read_write: list[str] = field(default_factory=list)
    deny: list[str] = field(default_factory=list)


@dataclass
class GovernanceConfig:
    auto_approve_safe_commands: bool = True
    require_human_intervention_on_deny: bool = True
    log_all_commands: bool = True


@dataclass
class PermissionsConfig:
    terminal: TerminalConfig = field(default_factory=TerminalConfig)
    filesystem: FilesystemConfig = field(default_factory=FilesystemConfig)


@dataclass
class RuntimeConfig:
    runtime: RuntimeMeta
    permissions: PermissionsConfig
    governance: GovernanceConfig


# ── Loader ────────────────────────────────────────────────────────────────────

def load_config(config_path: Path | None = None) -> RuntimeConfig:
    """
    Load antigravity.yaml from:
      1. Explicit path argument
      2. ANTIGRAVITY_CONFIG environment variable
      3. Repo root (relative to this file's parent.parent)

    Raises ConfigLoadError on missing file, parse error, or missing required keys.
    """
    if config_path is None:
        env_path = os.environ.get("ANTIGRAVITY_CONFIG")
        if env_path:
            config_path = Path(env_path)
        else:
            config_path = Path(__file__).parent.parent / "antigravity.yaml"

    path_str = str(config_path)

    if not config_path.exists():
        raise ConfigLoadError(path_str, "file not found")

    text = config_path.read_text(encoding="utf-8")
    if yaml is not None:
        try:
            raw = yaml.safe_load(text)
        except yaml.YAMLError as e:
            raise ConfigLoadError(path_str, f"YAML parse error: {e}")
    else:
        try:
            raw = _parse_yaml_fallback(text)
        except Exception as e:
            raise ConfigLoadError(path_str, f"YAML parse error: {e}")

    if not isinstance(raw, dict):
        raise ConfigLoadError(path_str, "top-level value must be a YAML mapping")

    for key in ("runtime", "permissions", "governance"):
        if key not in raw:
            raise ConfigLoadError(path_str, f"missing required top-level key: '{key}'")

    # ── runtime ───────────────────────────────────────────────────────────────
    rt = raw["runtime"]
    runtime_meta = RuntimeMeta(
        version=str(rt.get("version", "1.0")),
        execution_mode=str(rt.get("execution_mode", "restricted")),
    )

    # ── permissions ───────────────────────────────────────────────────────────
    perms = raw["permissions"]

    term_raw = perms.get("terminal", {}) or {}
    terminal = TerminalConfig(
        allow=list(term_raw.get("allow", []) or []),
        deny=list(term_raw.get("deny", []) or []),
    )

    fs_raw = perms.get("filesystem", {}) or {}
    filesystem = FilesystemConfig(
        read_only=list(fs_raw.get("read_only", []) or []),
        read_write=list(fs_raw.get("read_write", []) or []),
        deny=list(fs_raw.get("deny", []) or []),
    )

    permissions = PermissionsConfig(terminal=terminal, filesystem=filesystem)

    # ── governance ────────────────────────────────────────────────────────────
    gov = raw["governance"]
    governance = GovernanceConfig(
        auto_approve_safe_commands=bool(gov.get("auto_approve_safe_commands", True)),
        require_human_intervention_on_deny=bool(gov.get("require_human_intervention_on_deny", True)),
        log_all_commands=bool(gov.get("log_all_commands", True)),
    )

    return RuntimeConfig(
        runtime=runtime_meta,
        permissions=permissions,
        governance=governance,
    )
