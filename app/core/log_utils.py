"""Logging utilities for Steroids-Util."""

import time
from datetime import datetime
from pathlib import Path
from typing import Optional


class LogManager:
    """Manages logging for task execution."""
    
    def __init__(self):
        self.app_dir = Path(__file__).parent.parent.parent
        self.logs_dir = self.app_dir / "logs"
        self.logs_dir.mkdir(exist_ok=True)
        
        self.current_log_file: Optional[Path] = None
        
    def start_log(self, task_name: str, input_file: Optional[Path]):
        """Start a new log file for a task run."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_task_name = "".join(c for c in task_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
        safe_task_name = safe_task_name.replace(' ', '_')
        
        log_filename = f"{timestamp}_{safe_task_name}.log"
        self.current_log_file = self.logs_dir / log_filename
        
        # Write initial log entry
        with open(self.current_log_file, 'w') as f:
            f.write(f"Task: {task_name}\n")
            f.write(f"Started: {datetime.now().isoformat()}\n")
            if input_file:
                f.write(f"Input file: {input_file}\n")
            f.write("-" * 50 + "\n")
            
    def log_output(self, output: str):
        """Log output to the current log file."""
        if self.current_log_file:
            with open(self.current_log_file, 'a') as f:
                f.write(f"{datetime.now().strftime('%H:%M:%S')} - {output}\n")
                
    def finish_log(self, success: bool):
        """Finish the current log file."""
        if self.current_log_file:
            with open(self.current_log_file, 'a') as f:
                f.write("-" * 50 + "\n")
                f.write(f"Finished: {datetime.now().isoformat()}\n")
                f.write(f"Status: {'SUCCESS' if success else 'FAILED'}\n")
                
    def get_log_files(self) -> list:
        """Get list of all log files."""
        return sorted(self.logs_dir.glob("*.log"), key=lambda x: x.stat().st_mtime, reverse=True)
        
    def read_log(self, log_file: Path) -> str:
        """Read contents of a log file."""
        try:
            return log_file.read_text()
        except Exception:
            return "Error reading log file"
