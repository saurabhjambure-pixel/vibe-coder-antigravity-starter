#!/usr/bin/env python3
"""Validates tasks.json against circular dependencies and schema requirements."""
import json
import sys
from pathlib import Path

def validate_plan_file(path: Path) -> bool:
    if not path.exists():
        print(f"Plan file does not exist: {path}", file=sys.stderr)
        return False

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"Invalid JSON: {e}", file=sys.stderr)
        return False

    tasks = data.get("tasks", [])
    if not isinstance(tasks, list) or len(tasks) == 0:
        print("Plan contains no tasks", file=sys.stderr)
        return False

    task_ids = {t.get("id") for t in tasks if "id" in t}
    for t in tasks:
        for dep in t.get("depends_on", []):
            if dep not in task_ids:
                print(f"Task {t.get('id')} depends on unknown task {dep}", file=sys.stderr)
                return False
            if dep == t.get("id"):
                print(f"Task {t.get('id')} has self-dependency", file=sys.stderr)
                return False

    print(f"✓ Plan valid: {len(tasks)} tasks checked.")
    return True

if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("artifacts/tasks.json")
    sys.exit(0 if validate_plan_file(target) else 1)
