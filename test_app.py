#!/usr/bin/env python3
"""Simple test script to verify the application can start."""

import sys
from pathlib import Path

# Add the app directory to Python path
app_dir = Path(__file__).parent / "app"
sys.path.insert(0, str(app_dir))

try:
    from app.main import main
    print("+ Application imports successfully")
    print("+ All dependencies are available")
    print("\nTo run the application:")
    print("  uv run app/main.py")
    print("\nTo build executable:")
    print("  uv run pyinstaller build.spec")
except ImportError as e:
    print(f"- Import error: {e}")
    print("Make sure to run: uv sync")
    sys.exit(1)
except Exception as e:
    print(f"- Error: {e}")
    sys.exit(1)
