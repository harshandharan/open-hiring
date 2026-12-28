"""Day 2: Environment Verification Script (NVIDIA Domain 1).

Checks Python, OS, Git, Jupyter, VS Code, and key data libraries.
"""

from __future__ import annotations

import importlib.util
import platform
import shutil
import subprocess
import sys


def get_cmd_version(cmd: list[str]) -> str:
    exe = shutil.which(cmd[0])
    if not exe:
        return "NOT FOUND in PATH"
    try:
        res = subprocess.run([exe, *cmd[1:]], capture_output=True, text=True, timeout=10, check=False)
        out = (res.stdout or res.stderr).strip().splitlines()
        return out[0] if out else "Installed (no version output)"
    except Exception as exc:
        return f"Error checking version: {exc}"


def main() -> None:
    print("=== Domain 1 (NVIDIA) Environment Verification ===")
    print(f"OS           : {platform.platform()}")
    print(f"Architecture : {platform.machine()}")
    print(f"Python       : {sys.version.splitlines()[0]}")
    print(f"Executable   : {sys.executable}")
    print(f"Git          : {get_cmd_version(['git', '--version'])}")
    print(f"Jupyter      : {get_cmd_version(['jupyter', '--version'])}")
    print(f"VS Code      : {get_cmd_version(['code', '--version'])}")
    print(f"Node.js      : {get_cmd_version(['node', '--version'])}")

    print("\nData-Science Package Readiness (for Weeks 2-3):")
    for pkg in ("numpy", "pandas", "matplotlib", "notebook", "jupyterlab"):
        found = importlib.util.find_spec(pkg) is not None
        status = "INSTALLED" if found else "Not installed yet (optional in Week 1)"
        print(f"  - {pkg:<12}: {status}")


if __name__ == "__main__":
    main()
