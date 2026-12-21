"""Tests for schema/validate.py — SKILL.md and native Antigravity custom agent validation."""

import tempfile
import unittest
from pathlib import Path

from schema import validate


class TestSkillSchemaAndLint(unittest.TestCase):

    def setUp(self):
        self.skill_schema = validate.load_schema(validate.SKILL_SCHEMA_PATH)

    def test_repo_skills_pass_validation(self):
        failures = validate.validate_skills(self.skill_schema, verbose=False)
        self.assertEqual(failures, 0)

    def test_modern_antigravity_frontmatter_fields_accepted(self):
        data = {
            "name": "deploy-helper",
            "description": "Runs deployment checks only when explicitly invoked via slash command.",
            "disable-slash-command": True,
            "user-invocable": True,
            "allowed-tools": ["read_file", "run_command"],
        }
        errors = validate.validate_against_schema(data, self.skill_schema, "test")
        self.assertEqual(errors, [])

    def test_oversized_skill_triggers_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            skill_md = Path(tmp) / "SKILL.md"
            body = "x" * (validate.MAX_SKILL_BYTES + 100)
            skill_md.write_text(
                f"---\nname: big-skill\ndescription: Validates oversized skill warning behavior.\n---\n\n## Instructions\n1. Do work.\n\n## Guardrails\n- Keep concise.\n\n{body}\n",
                encoding="utf-8",
            )
            fm = validate.parse_skill_frontmatter(skill_md)
            self.assertIsNotNone(fm)
            warnings = validate.lint_skill_content(skill_md, fm)
            self.assertTrue(any("24000-byte" in w for w in warnings))


class TestAgentSchemaAndLint(unittest.TestCase):

    def setUp(self):
        self.legacy_schema = validate.load_schema(validate.AGENT_SCHEMA_PATH)
        self.native_schema = validate.load_schema(validate.NATIVE_AGENT_SCHEMA_PATH)

    def test_repo_agents_pass_validation(self):
        failures = validate.validate_agents(self.legacy_schema, self.native_schema, verbose=False)
        self.assertEqual(failures, 0)

    def test_native_agent_missing_skill_path_warns(self):
        with tempfile.TemporaryDirectory() as tmp:
            agent_md = Path(tmp) / "custom.md"
            agent_md.write_text(
                "---\nname: custom\ndescription: Custom test agent for validating missing skill warnings.\nskills:\n  - ../skills/nonexistent\n---\n\n# Custom\nFollow instructions.\n",
                encoding="utf-8",
            )
            fm, body = validate.parse_markdown_frontmatter(agent_md)
            self.assertIsNotNone(fm)
            self.assertEqual(validate.validate_against_schema(fm, self.native_schema, "custom.md"), [])
            warnings = validate.lint_native_agent_content(agent_md, fm, body)
            self.assertTrue(any("does not exist" in w for w in warnings))

    def test_exclude_default_components_subagent_without_send_message_warns(self):
        with tempfile.TemporaryDirectory() as tmp:
            agent_md = Path(tmp) / "isolated.md"
            agent_md.write_text(
                "---\nname: isolated\ndescription: Isolated subagent missing send_message tool.\nsubagent: true\nexcludeDefaultComponents: true\ntools:\n  - read_file\n---\n\n# Isolated\nRead files only.\n",
                encoding="utf-8",
            )
            fm, body = validate.parse_markdown_frontmatter(agent_md)
            warnings = validate.lint_native_agent_content(agent_md, fm, body)
            self.assertTrue(any("send_message" in w for w in warnings))


if __name__ == "__main__":
    unittest.main()
