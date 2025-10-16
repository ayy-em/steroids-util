"""File handling and drag-and-drop functionality."""

import shutil
import time
from pathlib import Path
from typing import Optional, Tuple


class FileHandler:
    """Handles file operations and type detection."""
    
    def __init__(self):
        self.app_dir = Path(__file__).parent.parent.parent
        self.inputs_temp_dir = self.app_dir / "inputs-temp"
        self.inputs_temp_dir.mkdir(exist_ok=True)
        
    def get_file_type(self, file_path: Path) -> str:
        """Determine the file type based on extension."""
        if not file_path.exists():
            return "unknown"
            
        suffix = file_path.suffix.lower()
        
        # Image types
        if suffix in {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg'}:
            return "image"
            
        # Video types
        if suffix in {'.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm', '.m4v'}:
            return "video"
            
        # Audio types
        if suffix in {'.mp3', '.wav', '.flac', '.aac', '.ogg', '.m4a'}:
            return "audio"
            
        # Document types
        if suffix in {'.pdf', '.doc', '.docx', '.txt', '.rtf'}:
            return "document"
            
        # JSON files
        if suffix == '.json':
            return "json"
            
        # URL (if it's a text file containing a URL)
        if suffix == '.txt':
            try:
                content = file_path.read_text().strip()
                if content.startswith(('http://', 'https://')):
                    return "url"
            except:
                pass
                
        return "unknown"
        
    def copy_to_temp(self, file_path: Path, work_on_original: bool = False) -> Path:
        """Copy file to temporary directory for processing."""
        if work_on_original:
            return file_path
            
        # Generate unique filename
        timestamp = int(time.time())
        temp_name = f"{timestamp}_{file_path.name}"
        temp_path = self.inputs_temp_dir / temp_name
        
        try:
            shutil.copy2(file_path, temp_path)
            return temp_path
        except Exception as e:
            # If copy fails, return original path
            return file_path
            
    def cleanup_temp_files(self):
        """Clean up temporary files older than 24 hours."""
        current_time = time.time()
        cutoff_time = current_time - (24 * 60 * 60)  # 24 hours
        
        for file_path in self.inputs_temp_dir.iterdir():
            if file_path.is_file():
                file_age = current_time - file_path.stat().st_mtime
                if file_age > cutoff_time:
                    try:
                        file_path.unlink()
                    except Exception:
                        pass  # Ignore cleanup errors
                        
    def get_file_info(self, file_path: Path) -> dict:
        """Get information about a file."""
        if not file_path.exists():
            return {"error": "File does not exist"}
            
        stat = file_path.stat()
        return {
            "name": file_path.name,
            "size": stat.st_size,
            "modified": stat.st_mtime,
            "type": self.get_file_type(file_path),
            "path": str(file_path)
        }
