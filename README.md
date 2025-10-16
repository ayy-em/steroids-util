# Steroids-Util

Cross-platform desktop utility app for unifying a bunch of everyday CLI and Python tools behind a simple UI.

<p align="center">
  <img src="assets/icon.png" alt="Steroids-Util Icon" width="256" height="256">
</p>


## Features

- **Task Management**: Launch preconfigured tasks with a simple button interface
- **Drag & Drop**: Drop files or URLs to automatically detect file types and show relevant actions
- **Live Output**: Real-time stdout/stderr display with scrollable console
- **Background Execution**: Tasks run in background threads to keep the UI responsive
- **Logging**: Automatic timestamped log files for each task execution
- **File Handling**: Automatic copying of input files to temporary directory (configurable)

## Requirements

- Python 3.12+
- uv (for dependency management)
- PySide6 (Qt6 Python bindings)

## Quick Start

1. **Install dependencies:**
   ```bash
   uv sync
   ```

2. **Run the application:**
   ```bash
   uv run app/main.py
   ```

3. **If you get a "pyvenv.cfg not found" error:**
   ```bash
   # Fix the virtual environment
   python scripts/fix_venv.py
   
   # Or use the convenience script
   run.bat  # Windows
   ./run.sh # Linux/Mac
   ```

4. **Build executable (optional):**
   ```bash
   uv run pyinstaller app/main.py --name steroids-util --onefile
   ```

## Project Structure

```
steroids-util/
├── app/                     # Main Python package
│   ├── main.py             # Application entry point
│   ├── ui/                 # UI components
│   │   └── main_window.py  # Main window implementation
│   ├── core/               # Core functionality
│   │   ├── config.py       # Configuration management
│   │   ├── task_runner.py  # Task execution
│   │   ├── file_handler.py # File operations
│   │   └── log_utils.py    # Logging utilities
│   └── widgets/            # Custom PySide widgets
│       ├── task_button.py  # Task button widget
│       └── drop_zone.py    # Drag & drop zone
├── tasks/                  # Task definitions and scripts
│   ├── catalog.yaml       # Task configuration
│   └── sample_scripts/    # Example Python scripts
├── secrets/               # User configuration
│   └── config.json        # API keys and settings
├── inputs-temp/           # Temporary input files
├── logs/                  # Task execution logs
└── pyproject.toml         # Project configuration
```

## Configuration

### Task Configuration (`tasks/catalog.yaml`)

Tasks are defined in YAML format:

```yaml
- name: Generate Thumbnails
  type: script
  script: tasks/sample_scripts/generate_thumbnails.py
  accepts: video
  description: "Extract evenly spaced thumbnails from a video"

- name: Launch FaceFusion
  type: command
  cwd: "D:/Python/facefusion"
  env: "facefusion"
  cmd: "conda run -n facefusion python facefusion.py run --open-browser"
  accepts: none
```

### Theme Configuration (`config/theme.yaml`)

Customize the application appearance:

```yaml
colors:
  header_text: "#fafafa"        # Main headers and titles
  primary_text: "#fafafa"       # Primary text content
  muted_text: "#cccccc"        # Secondary/muted text
  link: "#0078d4"              # Links and interactive elements
  main_dark: "#2b2b2b"         # Main dark background
  secondary: "#3c3c3c"        # Secondary panels
  accent: "#0078d4"            # Accent color for highlights

fonts:
  primary_family: "Segoe UI"    # Primary font family
  monospace_family: "Consolas" # Monospace font family
  header_size: 14              # Header text size
  primary_size: 10             # Primary text size
  secondary_size: 8            # Secondary text size

layout:
  button_height: 160           # Task button height
  dropzone_height: 150         # Drop zone height
  console_height: 300          # Console output height
```

And so long.

### Settings (`secrets/config.json`)

User-specific configuration:

```json
{
  "openai_api_key": "",
  "default_output_path": "D:/porn/nasty-porn/shame/",
  "work_on_original": false
}
```

## Usage

1. **Launch the app** - The main window will show available tasks on the left
2. **Drop files** - Drag and drop files or URLs into the drop zone on the right
3. **Select tasks** - Only relevant tasks will be shown based on file type
4. **Monitor output** - Watch real-time output in the console area
5. **Check logs** - All executions are logged to timestamped files in `/logs/`

## Development

### Code Style

This project uses `ruff` for linting and formatting:

```bash
# Format code
uv run ruff format .

# Check for issues
uv run ruff check .
```

### Pre-commit Hooks

Install pre-commit hooks:

```bash
uv run pre-commit install
```

### Theme Customization

Customize the application appearance by editing `config/theme.yaml`:

```bash
# View current theme settings
python scripts/customize_theme.py

# Edit theme configuration
# The application will automatically reload theme changes on restart
```

## License

Free for non-commercial use with attribution. No commercial use without permission (tho I'd be super fuckin impressed if you actually got someone to pay for that).

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request
