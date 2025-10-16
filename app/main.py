"""Main entry point for the Steroids-Util application."""

import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
from pathlib import Path

from app.ui.main_window import MainWindow


def main():
    """Launch the Steroids-Util application."""
    app = QApplication(sys.argv)
    app.setApplicationName("Steroids-Util")
    app.setApplicationVersion("0.1.0")
    app.setOrganizationName("Steroids-Util")
    
    # Set application icon
    app_dir = Path(__file__).parent.parent
    icon_path = app_dir / "assets" / "icon.png"
    if icon_path.exists():
        app.setWindowIcon(QIcon(str(icon_path)))
    
    # Set application style
    app.setStyle("Fusion")
    
    # Create and show main window
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
