#!/usr/bin/env python3
"""Script to help customize the application theme."""

import yaml
from pathlib import Path


def main():
    """Interactive theme customization."""
    config_dir = Path(__file__).parent.parent / "config"
    theme_file = config_dir / "theme.yaml"
    
    if not theme_file.exists():
        print("Theme file not found. Please run the application first to create it.")
        return
        
    print("Steroids-Util Theme Customizer")
    print("=" * 40)
    print()
    print("Current theme configuration:")
    print(f"Location: {theme_file}")
    print()
    
    with open(theme_file, 'r') as f:
        theme = yaml.safe_load(f)
    
    print("Available color categories:")
    for category, colors in theme.get('colors', {}).items():
        print(f"  {category}: {colors}")
    
    print()
    print("Available font settings:")
    for setting, value in theme.get('fonts', {}).items():
        print(f"  {setting}: {value}")
    
    print()
    print("Available spacing settings:")
    for setting, value in theme.get('spacing', {}).items():
        print(f"  {setting}: {value}")
    
    print()
    print("Available layout settings:")
    for setting, value in theme.get('layout', {}).items():
        print(f"  {setting}: {value}")
    
    print()
    print("To customize:")
    print("1. Edit the theme.yaml file directly")
    print("2. Use a YAML editor for better syntax highlighting")
    print("3. Restart the application to see changes")
    print()
    print("Color format: Use hex colors like #ffffff or #2b2b2b")
    print("Font sizes: Use point sizes like 10, 12, 14")
    print("Spacing: Use pixel values like 5, 10, 15")


if __name__ == "__main__":
    main()
