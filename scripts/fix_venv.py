#!/usr/bin/env python3
"""Fix UV virtual environment by creating missing pyvenv.cfg file."""

import sys
from pathlib import Path


def fix_venv():
    """Create missing pyvenv.cfg file for UV virtual environment."""
    venv_dir = Path(".venv")
    pyvenv_cfg = venv_dir / "pyvenv.cfg"
    
    if not venv_dir.exists():
        print("Error: .venv directory not found. Run 'uv sync' first.")
        return False
        
    if pyvenv_cfg.exists():
        print("pyvenv.cfg already exists. No fix needed.")
        return True
        
    # Get Python executable path
    python_exe = sys.executable
    python_dir = Path(python_exe).parent
    
    # Create pyvenv.cfg content
    content = f"""home = {python_dir}
implementation = CPython
version_info = {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}.final.0
include-system-site-packages = false
base-prefix = {python_dir}
base-exec-prefix = {python_dir}
base-executable = {python_exe}
"""
    
    try:
        with open(pyvenv_cfg, 'w') as f:
            f.write(content)
        print(f"Created pyvenv.cfg at {pyvenv_cfg}")
        print("UV virtual environment is now fixed!")
        return True
    except Exception as e:
        print(f"Error creating pyvenv.cfg: {e}")
        return False


if __name__ == "__main__":
    success = fix_venv()
    sys.exit(0 if success else 1)
