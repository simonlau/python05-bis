#!/usr/bin/env python3

import os.path
import site
import sys


def main() -> None:
    is_in_venv = sys.prefix != sys.base_prefix
    if is_in_venv:
        status = "The laboratory is sealed"
    else:
        status = "You are working in the open:"
    print(f"LABORATORY STATUS {status}:\n")

    print(f"Current Python: {sys.executable}")
    if not is_in_venv:
        print("Virtual Environment: None detected")
    else:
        # ruff: ignore[os-path-basename]
        venv_dir = os.path.basename(os.path.normpath(sys.prefix))
        print(f"Virtual Environment: {venv_dir}")
        print(f"Environment Path: {sys.prefix}")

    if len(site.getsitepackages()) < 0:
        reagent_install_path = ""
    else:
        reagent_install_path = site.getsitepackages()[0]

    if is_in_venv:
        msg = f"""
SUCCESS: You are working in an isolated environment!
Safe to install reagents without affecting the global system.

Reagent installation path:
{reagent_install_path}
"""
    else:
        msg = """
WARNING: You are in the global environment!
Every reagent you install here leaks into the whole system.

To seal the laboratory, run:
python3 -m venv lab_env  # or uv venv
source lab_env/bin/activate # On Unix
lab_env\\Scripts\\activate # On Windows

Then run this program again.
        """
    print(msg)


if __name__ == "__main__":
    main()
