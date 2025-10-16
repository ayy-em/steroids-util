"""Main window for the Steroids-Util application."""

import json
from pathlib import Path
from typing import Optional

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QSplitter,
    QPushButton,
    QTextEdit,
    QLabel,
    QMenuBar,
    QMenu,
    QMessageBox,
    QFileDialog,
    QGroupBox,
    QScrollArea,
    QFrame,
)
from PySide6.QtCore import Qt, QThread, Signal, QTimer
from PySide6.QtGui import QDragEnterEvent, QDropEvent, QAction

from app.core.config import ConfigManager
from app.core.task_runner import TaskRunner
from app.core.file_handler import FileHandler
from app.core.theme_manager import ThemeManager
from app.widgets.task_button import TaskButton
from app.widgets.drop_zone import DropZone


class MainWindow(QMainWindow):
    """Main application window."""
    
    def __init__(self):
        super().__init__()
        self.config_manager = ConfigManager()
        self.task_runner = TaskRunner()
        self.file_handler = FileHandler()
        self.theme_manager = ThemeManager()
        
        self.current_input_file: Optional[Path] = None
        self.running_tasks = {}
        
        self.setup_ui()
        self.setup_connections()
        self.load_tasks()
        
    def setup_ui(self):
        """Set up the user interface."""
        self.setWindowTitle("Steroids-Util")
        
        # Set window icon
        app_dir = Path(__file__).parent.parent.parent
        icon_path = app_dir / "assets" / "icon.png"
        if icon_path.exists():
            from PySide6.QtGui import QIcon
            self.setWindowIcon(QIcon(str(icon_path)))
        
        # Set window size from theme
        min_width = self.theme_manager.get_layout('min_width')
        min_height = self.theme_manager.get_layout('min_height')
        default_width = self.theme_manager.get_layout('default_width')
        default_height = self.theme_manager.get_layout('default_height')
        
        self.setMinimumSize(min_width, min_height)
        self.resize(default_width, default_height)
        
        # Apply theme styling
        self.setStyleSheet(self.theme_manager.get_main_window_style())
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(10, 10, 10, 10)
        
        # Create splitter for left and right panels
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        # Left panel - Task buttons
        self.setup_left_panel(splitter)
        
        # Right panel - Drop zone and console
        self.setup_right_panel(splitter)
        
        # Set splitter proportions
        splitter.setSizes([400, 800])
        
        # Setup menu bar
        self.setup_menu_bar()
        
    def setup_left_panel(self, parent):
        """Set up the left panel with task buttons."""
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 10, 0)
        
        # Task buttons container
        self.task_buttons_container = QScrollArea()
        self.task_buttons_container.setWidgetResizable(True)
        self.task_buttons_container.setFrameStyle(QFrame.NoFrame)
        
        self.task_buttons_widget = QWidget()
        self.task_buttons_layout = QVBoxLayout(self.task_buttons_widget)
        self.task_buttons_layout.setContentsMargins(0, 0, 0, 0)
        
        self.task_buttons_container.setWidget(self.task_buttons_widget)
        left_layout.addWidget(self.task_buttons_container)
        
        parent.addWidget(left_widget)
        
    def setup_right_panel(self, parent):
        """Set up the right panel with drop zone and console."""
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        right_layout.setContentsMargins(10, 0, 0, 0)
        
        # Drop zone
        self.drop_zone = DropZone(self.theme_manager)
        dropzone_height = self.theme_manager.get_layout('dropzone_height')
        self.drop_zone.setMinimumHeight(dropzone_height)
        right_layout.addWidget(self.drop_zone)
        
        # Console output
        console_group = QGroupBox("Console Output")
        console_layout = QVBoxLayout(console_group)
        
        self.console_output = QTextEdit()
        self.console_output.setReadOnly(True)
        console_height = self.theme_manager.get_layout('console_height')
        self.console_output.setMinimumHeight(console_height)
        console_layout.addWidget(self.console_output)
        
        right_layout.addWidget(console_group)
        
        parent.addWidget(right_widget)
        
    def setup_menu_bar(self):
        """Set up the menu bar."""
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu("&File")
        
        settings_action = QAction("&Settings", self)
        settings_action.triggered.connect(self.open_settings)
        file_menu.addAction(settings_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("E&xit", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        # Help menu
        help_menu = menubar.addMenu("&Help")
        
        about_action = QAction("&About", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
    def setup_connections(self):
        """Set up signal connections."""
        self.drop_zone.file_dropped.connect(self.on_file_dropped)
        self.task_runner.task_started.connect(self.on_task_started)
        self.task_runner.task_finished.connect(self.on_task_finished)
        self.task_runner.output_received.connect(self.on_output_received)
        
    def load_tasks(self):
        """Load tasks from configuration."""
        tasks = self.config_manager.get_tasks()
        
        # Clear existing buttons
        for i in reversed(range(self.task_buttons_layout.count())):
            child = self.task_buttons_layout.itemAt(i).widget()
            if child:
                child.setParent(None)
        
        # Create task buttons
        for task in tasks:
            button = TaskButton(task, self.theme_manager)
            button.clicked.connect(lambda checked, t=task: self.run_task(t))
            self.task_buttons_layout.addWidget(button)
            
        # Add stretch to push buttons to top
        self.task_buttons_layout.addStretch()
        
    def on_file_dropped(self, file_path: Path):
        """Handle file drop event."""
        self.current_input_file = file_path
        self.drop_zone.set_file_path(file_path)
        
        # Filter tasks based on file type
        self.filter_tasks_by_file_type(file_path)
        
    def filter_tasks_by_file_type(self, file_path: Path):
        """Filter visible tasks based on dropped file type."""
        file_type = self.file_handler.get_file_type(file_path)
        
        for i in range(self.task_buttons_layout.count()):
            item = self.task_buttons_layout.itemAt(i)
            if item and item.widget():
                button = item.widget()
                if isinstance(button, TaskButton):
                    # Show button if it accepts this file type or accepts any
                    if button.task.get('accepts') == 'none' or button.task.get('accepts') == file_type:
                        button.setVisible(True)
                    else:
                        button.setVisible(False)
                        
    def run_task(self, task):
        """Run a selected task."""
        if not self.current_input_file and task.get('accepts') != 'none':
            QMessageBox.warning(self, "No Input", "Please drop a file first.")
            return
            
        # Start task in background thread
        self.task_runner.run_task(task, self.current_input_file)
        
    def on_task_started(self, task_name: str):
        """Handle task started event."""
        self.console_output.append(f"Starting task: {task_name}")
        
    def on_task_finished(self, task_name: str, success: bool):
        """Handle task finished event."""
        status = "completed successfully" if success else "failed"
        self.console_output.append(f"Task '{task_name}' {status}")
        
    def on_output_received(self, output: str):
        """Handle output from running task."""
        self.console_output.append(output)
        # Auto-scroll to bottom
        self.console_output.ensureCursorVisible()
        
    def open_settings(self):
        """Open settings dialog."""
        # TODO: Implement settings dialog
        QMessageBox.information(self, "Settings", "Settings dialog not yet implemented.")
        
    def show_about(self):
        """Show about dialog."""
        QMessageBox.about(
            self,
            "About Steroids-Util",
            "Steroids-Util v0.1.0\n\n"
            "A cross-platform desktop utility app for unifying CLI and Python tools.\n\n"
            "Free for non-commercial use with attribution.\n"
            "No commercial use without permission."
        )
