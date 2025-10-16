#!/usr/bin/env python3
"""Trim out the first 3 seconds of the video using ffmpeg, keeping the rest."""

import subprocess
import sys
from pathlib import Path

def trim_video(input_file: Path, output_received, config_manager):
    """Trim out the first 3 seconds, keeping the rest of the video."""
    if not input_file or not input_file.exists():
        output_received("Error: No input file provided or file does not exist")
        return

    # Check if ffmpeg is available
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        output_received("Error: ffmpeg not found. Please install ffmpeg.")
        return

    # Cut out the first 3 seconds, i.e., start at 00:00:03 and keep the rest
    start_time = "00:00:03"

    output_received(f"Trimming video: {input_file.name}")
    output_received(f"Cutting out the first 3 seconds (starting at {start_time})")

    # Create output filename
    output_file = input_file.parent / f"{input_file.stem}_trimmed{input_file.suffix}"

    # Build ffmpeg command: seek to 3s, copy the rest of the video, don't specify -t
    cmd = [
        "ffmpeg", "-y", "-ss", start_time, "-i", str(input_file),
        "-c", "copy",  # Copy streams without re-encoding for speed
        str(output_file)
    ]

    output_received("Starting video trim...")

    try:
        # Run ffmpeg with real-time output
        process = subprocess.Popen(
            cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            universal_newlines=True, text=True
        )

        for line in process.stdout:
            if "time=" in line:
                # Extract time information from ffmpeg output
                parts = line.split()
                for part in parts:
                    if part.startswith("time="):
                        time_str = part.split("=")[1]
                        output_received(f"Progress: {time_str}")
                        break

        process.wait()

        if process.returncode == 0:
            output_received("✓ Video trim complete!")
            output_received(f"Output: {output_file.name}")

            # Show file sizes
            original_size = input_file.stat().st_size
            new_size = output_file.stat().st_size
            output_received(f"Original: {original_size:,} bytes")
            output_received(f"Trimmed: {new_size:,} bytes")
        else:
            output_received("✗ Video trim failed")

    except Exception as e:
        output_received(f"Error trimming video: {e}")


if __name__ == "__main__":
    # This will be called when the script is executed directly
    # The main app will pass the required parameters
    pass
