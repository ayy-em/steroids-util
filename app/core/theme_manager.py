"""Theme management for Steroids-Util."""

import yaml
from pathlib import Path
from typing import Dict, Any


class ThemeManager:
    """Manages application theming and styling."""
    
    def __init__(self):
        self.app_dir = Path(__file__).parent.parent.parent
        self.theme_file = self.app_dir / "config" / "theme.yaml"
        self.theme_config = self._load_theme()
        
    def _load_theme(self) -> Dict[str, Any]:
        """Load theme configuration from YAML file."""
        if not self.theme_file.exists():
            # Create default theme if it doesn't exist
            self._create_default_theme()
            
        with open(self.theme_file, 'r') as f:
            return yaml.safe_load(f)
            
    def _create_default_theme(self):
        """Create default theme configuration."""
        self.theme_file.parent.mkdir(exist_ok=True)
        # The theme.yaml file is already created above
        
    def get_color(self, color_name: str) -> str:
        """Get a color value by name."""
        return self.theme_config.get('colors', {}).get(color_name, '#fafafa')
        
    def get_font(self, font_name: str) -> str:
        """Get a font family by name."""
        font_key = f"{font_name}_family"
        return self.theme_config.get('fonts', {}).get(font_key, 'Segoe UI')
        
    def get_font_size(self, size_name: str) -> int:
        """Get a font size by name."""
        size_key = f"{size_name}_size"
        return self.theme_config.get('fonts', {}).get(size_key, 10)
        
    def get_spacing(self, spacing_name: str) -> int:
        """Get a spacing value by name."""
        return self.theme_config.get('spacing', {}).get(spacing_name, 10)
        
    def get_layout(self, layout_name: str) -> int:
        """Get a layout value by name."""
        return self.theme_config.get('layout', {}).get(layout_name, 100)
        
    def get_main_window_style(self) -> str:
        """Get the main window stylesheet."""
        colors = self.theme_config.get('colors', {})
        fonts = self.theme_config.get('fonts', {})
        
        return f"""
            QMainWindow {{
                background-color: {colors.get('main_dark', '#2b2b2b')};
                color: {colors.get('primary_text', '#fafafa')};
            }}
            QWidget {{
                background-color: {colors.get('main_dark', '#2b2b2b')};
                color: {colors.get('primary_text', '#fafafa')};
            }}
            QGroupBox {{
                font-weight: {fonts.get('header_weight', 'bold')};
                border: 2px solid {colors.get('button_border', '#555555')};
                border-radius: {self.get_spacing('small_radius')}px;
                margin-top: 1ex;
                padding-top: {self.get_spacing('medium')}px;
                background-color: {colors.get('secondary', '#3c3c3c')};
            }}
            QGroupBox::title {{
                subcontrol-origin: margin;
                left: {self.get_spacing('medium')}px;
                padding: 0 {self.get_spacing('small')}px 0 {self.get_spacing('small')}px;
                color: {colors.get('header_text', '#ffffff')};
            }}
            QTextEdit {{
                background-color: {colors.get('console_bg', '#1e1e1e')};
                color: {colors.get('console_text', '#ffffff')};
                border: 1px solid {colors.get('button_border', '#555555')};
                border-radius: {self.get_spacing('small_radius')}px;
                padding: {self.get_spacing('small')}px;
                font-family: {fonts.get('monospace_family', 'Consolas')};
                font-size: {fonts.get('console_size', 9)}pt;
            }}
            QScrollArea {{
                background-color: {colors.get('main_dark', '#2b2b2b')};
                border: none;
            }}
        """
        
    def get_task_button_style(self) -> str:
        """Get the task button stylesheet."""
        colors = self.theme_config.get('colors', {})
        fonts = self.theme_config.get('fonts', {})
        
        return f"""
            QPushButton {{
                border: 2px solid {colors.get('button_border', '#555555')};
                border-radius: {self.get_spacing('medium_radius')}px;
                background-color: {colors.get('button_bg', '#3c3c3c')};
                color: {colors.get('primary_text', '#ffffff')};
                text-align: center;
                padding: {self.get_spacing('small')}px;
                font-family: {fonts.get('primary_family', 'Segoe UI')};
                font-size: {fonts.get('primary_size', 10)}pt;
            }}
            QPushButton:hover {{
                border-color: {colors.get('accent', '#0078d4')};
                background-color: {colors.get('button_hover', '#4a4a4a')};
            }}
            QPushButton:pressed {{
                background-color: {colors.get('button_pressed', '#2a2a2a')};
                border-color: {colors.get('link_visited', '#005a9e')};
            }}
        """
        
    def get_dropzone_style(self) -> str:
        """Get the drop zone stylesheet."""
        colors = self.theme_config.get('colors', {})
        
        return f"""
            DropZone {{
                border: 2px dashed {colors.get('dropzone_border', '#666666')};
                border-radius: {self.get_spacing('large_radius')}px;
                background-color: {colors.get('dropzone_bg', '#3c3c3c')};
                color: {colors.get('primary_text', '#ffffff')};
            }}
            DropZone:hover {{
                border-color: {colors.get('accent', '#0078d4')};
                background-color: {colors.get('dropzone_hover', '#4a4a4a')};
            }}
        """
        
    def get_dropzone_active_style(self) -> str:
        """Get the drop zone active stylesheet."""
        colors = self.theme_config.get('colors', {})
        
        return f"""
            DropZone {{
                border: 2px dashed {colors.get('accent', '#0078d4')};
                border-radius: {self.get_spacing('large_radius')}px;
                background-color: {colors.get('dropzone_active', '#4a4a4a')};
                color: {colors.get('primary_text', '#ffffff')};
            }}
        """
