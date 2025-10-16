"""Custom task button widget."""

from PySide6.QtWidgets import QPushButton, QVBoxLayout, QLabel
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class TaskButton(QPushButton):
    """Custom button for task execution."""
    
    def __init__(self, task, theme_manager):
        super().__init__()
        self.task = task
        self.theme_manager = theme_manager
        
        self.setup_ui()
        
    def setup_ui(self):
        """Set up the button UI."""
        # Create a custom layout for the button
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Task name
        name_label = QLabel(self.task.get('name', 'Unnamed Task'))
        name_label.setAlignment(Qt.AlignCenter)
        name_font = QFont()
        name_font.setBold(True)
        name_font.setPointSize(self.theme_manager.get_font_size('header'))
        name_font.setFamily(self.theme_manager.get_font('primary'))
        name_label.setFont(name_font)
        name_label.setStyleSheet(f"color: {self.theme_manager.get_color('header_text')};")
        layout.addWidget(name_label)
        
        # Task description (if available)
        if 'description' in self.task:
            desc_label = QLabel(self.task['description'])
            desc_label.setAlignment(Qt.AlignCenter)
            desc_label.setWordWrap(True)
            desc_label.setStyleSheet(f"color: {self.theme_manager.get_color('muted_text')}; font-size: {self.theme_manager.get_font_size('secondary')}pt;")
            layout.addWidget(desc_label)
        
        # Task type indicator
        type_label = QLabel(f"Type: {self.task.get('type', 'unknown')}")
        type_label.setAlignment(Qt.AlignCenter)
        type_label.setStyleSheet(f"color: {self.theme_manager.get_color('muted_text')}; font-size: {self.theme_manager.get_font_size('secondary')}pt;")
        layout.addWidget(type_label)
        
        # Accepts indicator
        accepts = self.task.get('accepts', 'none')
        if accepts != 'none':
            accepts_label = QLabel(f"Accepts: {accepts}")
            accepts_label.setAlignment(Qt.AlignCenter)
            accepts_label.setStyleSheet(f"color: {self.theme_manager.get_color('link')}; font-size: {self.theme_manager.get_font_size('secondary')}pt;")
            layout.addWidget(accepts_label)
        
        # Style the button
        button_height = self.theme_manager.get_layout('button_height')
        self.setMinimumHeight(button_height)
        self.setStyleSheet(self.theme_manager.get_task_button_style())
