"""Day 2: Environment, OS & Hardware Baseline Check (Samsung SFT)."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys


def version_of(cmd: list[str]) -> str:
    exe = shutil.which(cmd[0])
    if not exe:
        return "NOT FOUND in PATH"
    try:
        res = subprocess.run([exe, *cmd[1:]], capture_output=True, text=True, timeout=10, check=False)
        lines = (res.stdout or res.stderr).strip().splitlines()
        return lines[0] if lines else "Installed"
    except Exception as exc:
        return f"Error: {exc}"


def main() -> None:
    print("=== Samsung Solve for Tomorrow: Environment & System Baseline ===")
    print(f"OS             : {platform.platform()}")
    print(f"Architecture   : {platform.machine()}")
    print(f"Logical CPUs   : {os.cpu_count()}")
    print(f"Python         : {sys.version.splitlines()[0]}")
    print(f"Git            : {version_of(['git', '--version'])}")
    print(f"VS Code        : {version_of(['code', '--version'])}")
    print(f"Working Dir    : {os.getcwd()}")


if __name__ == "__main__":
    main()
