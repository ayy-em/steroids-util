"""Custom drop zone widget for file and URL handling."""

from pathlib import Path
from typing import Optional

from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QFrame
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QDragEnterEvent, QDropEvent, QPainter, QPen, QFont


class DropZone(QFrame):
    """Custom drop zone for files and URLs."""
    
    file_dropped = Signal(Path)
    
    def __init__(self, theme_manager):
        super().__init__()
        self.theme_manager = theme_manager
        self.current_file: Optional[Path] = None
        self.setup_ui()
        self.setAcceptDrops(True)
        
    def setup_ui(self):
        """Set up the drop zone UI."""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Main label
        self.main_label = QLabel("Drop files or URLs here")
        self.main_label.setAlignment(Qt.AlignCenter)
        font = QFont()
        font.setPointSize(self.theme_manager.get_font_size('header'))
        font.setBold(True)
        print("!!!!")
        print("Font family: ", self.theme_manager.get_font('primary'), "type: ", type(self.theme_manager.get_font('primary')))
        font.setFamily(self.theme_manager.get_font('primary'))
        self.main_label.setFont(font)
        self.main_label.setStyleSheet(f"color: {self.theme_manager.get_color('header_text')};")
        layout.addWidget(self.main_label)
        
        # Subtitle
        subtitle = QLabel("Supported: Images, Videos, URLs, JSON files")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet(f"color: {self.theme_manager.get_color('muted_text')}; font-size: {self.theme_manager.get_font_size('primary')}pt;")
        layout.addWidget(subtitle)
        
        # Current file display
        self.file_label = QLabel("")
        self.file_label.setAlignment(Qt.AlignCenter)
        self.file_label.setStyleSheet(f"color: {self.theme_manager.get_color('link')}; font-size: {self.theme_manager.get_font_size('console')}pt;")
        self.file_label.setWordWrap(True)
        layout.addWidget(self.file_label)
        
        # Style the drop zone
        self.setStyleSheet(self.theme_manager.get_dropzone_style())
        
    def dragEnterEvent(self, event: QDragEnterEvent):
        """Handle drag enter event."""
        if event.mimeData().hasUrls() or event.mimeData().hasText():
            event.acceptProposedAction()
            self.setStyleSheet(self.theme_manager.get_dropzone_active_style())
        else:
            event.ignore()
            
    def dragLeaveEvent(self, event):
        """Handle drag leave event."""
        self.reset_style()
        
    def dropEvent(self, event: QDropEvent):
        """Handle drop event."""
        self.reset_style()
        
        if event.mimeData().hasUrls():
            urls = event.mimeData().urls()
            if urls:
                url = urls[0]
                if url.isLocalFile():
                    file_path = Path(url.toLocalFile())
                    self.handle_file_drop(file_path)
                else:
                    # Handle URL
                    self.handle_url_drop(url.toString())
        elif event.mimeData().hasText():
            text = event.mimeData().text()
            if text.startswith(('http://', 'https://')):
                self.handle_url_drop(text)
            else:
                # Treat as file path
                file_path = Path(text)
                if file_path.exists():
                    self.handle_file_drop(file_path)
                    
        event.acceptProposedAction()
        
    def handle_file_drop(self, file_path: Path):
        """Handle dropped file."""
        if file_path.exists():
            self.current_file = file_path
            self.file_label.setText(f"File: {file_path.name}")
            self.file_dropped.emit(file_path)
            
    def handle_url_drop(self, url: str):
        """Handle dropped URL."""
        # For now, just show the URL
        self.file_label.setText(f"URL: {url}")
        # TODO: Implement URL handling
        
    def set_file_path(self, file_path: Path):
        """Set the current file path."""
        self.current_file = file_path
        self.file_label.setText(f"File: {file_path.name}")
        
    def reset_style(self):
        """Reset the drop zone style."""
        self.setStyleSheet(self.theme_manager.get_dropzone_style())
