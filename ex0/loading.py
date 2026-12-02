#!/usr/bin/env python3

import importlib
from importlib.metadata import metadata


def check_dep(module: str) -> bool:
    name, version = "", ""
    try:
        importlib.import_module(module)
        name = metadata(module)["Name"]
        version = metadata(module)["Version"]
        summary = metadata(module)["Summary"]
        print(f"[OK] {name} ({version}) - {summary} ready")
    except KeyError:
        print(f"[OK] {name} ({version}) - ready")
        return True
    except ImportError:
        print(f"[KO] {module} not ready")
        print(f"pip install {module}")
        print(f"poetry add {module}")
        print(f"uv add {module}")
        return False
    else:
        return True


def main() -> None:
    print("\nREAGENT STATUS: Loading reagents...\n")

    print("Checking dependencies:")
    modules = ["pandas", "numpy"]
    result = [check_dep(module) for module in modules]
    if not all(result):
        return

    msg = """
pip vs Poetry:
requirements.txt declares what to install; pip resolves it at install time.
pyproject.toml declares the same constraints, and Poetry pins the resolved
versions in poetry.lock so every install is identical.

All reagents present and accounted for.
"""
    print(msg)


if __name__ == "__main__":
    main()
