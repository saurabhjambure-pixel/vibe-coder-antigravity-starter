#!/usr/bin/env python3
import sys
from pathlib import Path
target = Path(__file__).resolve().parent.parent.parent / "hooks" / "security_guard.py"
with open(target) as f:
    code = f.read()
exec(code)
