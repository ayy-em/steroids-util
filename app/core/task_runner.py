"""Task execution and management for Steroids-Util."""

import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Dict, Any, Optional

from PySide6.QtCore import QObject, Signal, QThread

from app.core.config import ConfigManager
from app.core.log_utils import LogManager


class TaskWorker(QThread):
    """Worker thread for task execution."""
    
    output_received = Signal(str)
    task_finished = Signal(str, bool)
    
    def __init__(self, task: Dict[str, Any], input_file: Optional[Path], config_manager: ConfigManager):
        super().__init__()
        self.task = task
        self.input_file = input_file
        self.config_manager = config_manager
        self.log_manager = LogManager()
        self.process = None
        self._stop_requested = False
        
    def run(self):
        """Execute the task."""
        task_name = self.task.get('name', 'Unknown Task')
        
        try:
            if self.task.get('type') == 'command':
                self._run_command()
            elif self.task.get('type') == 'script':
                self._run_script()
            else:
                self.output_received.emit(f"Unknown task type: {self.task.get('type')}")
                self.task_finished.emit(task_name, False)
                return
                
            self.task_finished.emit(task_name, True)
            
        except Exception as e:
            self.output_received.emit(f"Error: {str(e)}")
            self.task_finished.emit(task_name, False)
            
    def _run_command(self):
        """Run a command task."""
        cmd = self.task.get('cmd', '')
        cwd = self.task.get('cwd', '.')
        env = self.task.get('env', '')
        
        # Prepare environment
        env_vars = None
        if env:
            # TODO: Handle conda environment activation
            pass
            
        # Start process
        self.process = subprocess.Popen(
            cmd,
            shell=True,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            env=env_vars
        )
        
        # Read output in real-time
        for line in iter(self.process.stdout.readline, ''):
            if self._stop_requested:
                break
            self.output_received.emit(line.rstrip())
            self.log_manager.log_output(line)
            
        # Wait for process to complete
        if not self._stop_requested:
            self.process.wait()
            
    def _run_script(self):
        """Run a Python script task."""
        script_path = Path(self.task.get('script', ''))
        if not script_path.exists():
            self.output_received.emit(f"Script not found: {script_path}")
            return
            
        # Import and run the script
        sys.path.insert(0, str(script_path.parent))
        
        try:
            # Execute the script
            exec(open(script_path).read(), {
                'input_file': self.input_file,
                'output_received': self.output_received,
                'config_manager': self.config_manager
            })
        except Exception as e:
            self.output_received.emit(f"Script error: {str(e)}")
            
    def stop(self):
        """Stop the running task."""
        self._stop_requested = True
        if self.process:
            try:
                self.process.terminate()
                time.sleep(1)
                if self.process.poll() is None:
                    self.process.kill()
            except Exception as e:
                self.output_received.emit(f"Error stopping process: {str(e)}")


class TaskRunner(QObject):
    """Manages task execution and monitoring."""
    
    task_started = Signal(str)
    task_finished = Signal(str, bool)
    output_received = Signal(str)
    
    def __init__(self):
        super().__init__()
        self.config_manager = ConfigManager()
        self.log_manager = LogManager()
        self.running_tasks: Dict[str, TaskWorker] = {}
        
    def run_task(self, task: Dict[str, Any], input_file: Optional[Path]):
        """Start a task execution."""
        task_name = task.get('name', 'Unknown Task')
        
        # Create log file for this run
        self.log_manager.start_log(task_name, input_file)
        
        # Create and start worker thread
        worker = TaskWorker(task, input_file, self.config_manager)
        worker.output_received.connect(self.output_received)
        worker.task_finished.connect(self.task_finished)
        
        self.running_tasks[task_name] = worker
        worker.start()
        
        self.task_started.emit(task_name)
        
    def stop_task(self, task_name: str):
        """Stop a running task."""
        if task_name in self.running_tasks:
            self.running_tasks[task_name].stop()
            self.running_tasks[task_name].wait()
            del self.running_tasks[task_name]
            
    def get_running_tasks(self) -> list:
        """Get list of currently running tasks."""
        return list(self.running_tasks.keys())
