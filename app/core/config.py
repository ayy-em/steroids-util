"""Configuration management for Steroids-Util."""

import json
import yaml
from pathlib import Path
from typing import Dict, List, Any, Optional


class ConfigManager:
    """Manages application configuration and task definitions."""
    
    def __init__(self):
        self.app_dir = Path(__file__).parent.parent.parent
        self.tasks_file = self.app_dir / "tasks" / "catalog.yaml"
        self.secrets_file = self.app_dir / "secrets" / "config.json"
        self.runs_file = self.app_dir / "logs" / "runs.json"
        
        # Ensure directories exist
        self.tasks_file.parent.mkdir(exist_ok=True)
        self.secrets_file.parent.mkdir(exist_ok=True)
        self.runs_file.parent.mkdir(exist_ok=True)
        
        # Load configuration
        self._load_secrets()
        
    def _load_secrets(self):
        """Load secrets configuration."""
        if self.secrets_file.exists():
            with open(self.secrets_file, 'r') as f:
                self.secrets = json.load(f)
        else:
            # Create default secrets
            self.secrets = {
                "openai_api_key": "",
                "default_output_path": str(Path.home() / "Videos" / "processed"),
                "work_on_original": False
            }
            self._save_secrets()
            
    def _save_secrets(self):
        """Save secrets configuration."""
        with open(self.secrets_file, 'w') as f:
            json.dump(self.secrets, f, indent=2)
            
    def get_tasks(self) -> List[Dict[str, Any]]:
        """Load tasks from YAML configuration."""
        if not self.tasks_file.exists():
            self._create_default_tasks()
            
        with open(self.tasks_file, 'r') as f:
            return yaml.safe_load(f) or []
            
    def _create_default_tasks(self):
        """Create default task configuration."""
        default_tasks = [
            {
                "name": "Generate Thumbnails",
                "type": "script",
                "script": "tasks/sample_scripts/generate_thumbnails.py",
                "accepts": "video",
                "description": "Extract evenly spaced thumbnails from a video"
            },
            {
                "name": "Convert to WebP",
                "type": "script", 
                "script": "tasks/sample_scripts/convert_to_webp.py",
                "accepts": "image",
                "description": "Convert images to WebP format"
            },
            {
                "name": "Trim Video",
                "type": "script",
                "script": "tasks/sample_scripts/trim_video.py", 
                "accepts": "video",
                "description": "Trim video to specified time range"
            },
            {
                "name": "Launch FaceFusion",
                "type": "command",
                "cwd": "D:/Python/facefusion",
                "env": "facefusion",
                "cmd": "conda run -n facefusion python facefusion.py run --open-browser",
                "accepts": "none"
            }
        ]
        
        with open(self.tasks_file, 'w') as f:
            yaml.dump(default_tasks, f, default_flow_style=False)
            
    def get_secret(self, key: str, default: Any = None) -> Any:
        """Get a secret value."""
        return self.secrets.get(key, default)
        
    def set_secret(self, key: str, value: Any):
        """Set a secret value."""
        self.secrets[key] = value
        self._save_secrets()
        
    def log_run(self, task_name: str, input_file: Optional[Path], success: bool):
        """Log a task run to the runs history."""
        runs = []
        if self.runs_file.exists():
            with open(self.runs_file, 'r') as f:
                runs = json.load(f)
                
        run_entry = {
            "timestamp": str(Path().cwd()),  # TODO: Use proper timestamp
            "task_name": task_name,
            "input_file": str(input_file) if input_file else None,
            "success": success
        }
        
        runs.append(run_entry)
        
        # Keep only last 100 runs
        if len(runs) > 100:
            runs = runs[-100:]
            
        with open(self.runs_file, 'w') as f:
            json.dump(runs, f, indent=2)
