#!/usr/bin/env python3
"""Generate thumbnails from video using ffmpeg."""

import subprocess
import sys
from pathlib import Path


def generate_thumbnails(input_file: Path, output_received, config_manager):
    """Generate thumbnails from video file."""
    if not input_file or not input_file.exists():
        output_received("Error: No input file provided or file does not exist")
        return
        
    # Check if ffmpeg is available
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        output_received("Error: ffmpeg not found. Please install ffmpeg.")
        return
        
    # Create output directory
    output_dir = input_file.parent / f"{input_file.stem}_thumbnails"
    output_dir.mkdir(exist_ok=True)
    
    output_received(f"Generating thumbnails for: {input_file.name}")
    output_received(f"Output directory: {output_dir}")
    
    # Get video duration
    try:
        result = subprocess.run([
            "ffprobe", "-v", "quiet", "-show_entries", "format=duration",
            "-of", "csv=p=0", str(input_file)
        ], capture_output=True, text=True, check=True)
        
        duration = float(result.stdout.strip())
        output_received(f"Video duration: {duration:.2f} seconds")
        
        # Generate 10 evenly spaced thumbnails
        num_thumbnails = 10
        interval = duration / (num_thumbnails + 1)
        
        for i in range(1, num_thumbnails + 1):
            timestamp = i * interval
            output_file = output_dir / f"thumb_{i:02d}.jpg"
            
            cmd = [
                "ffmpeg", "-y", "-i", str(input_file),
                "-ss", str(timestamp), "-vframes", "1",
                "-q:v", "2", str(output_file)
            ]
            
            output_received(f"Generating thumbnail {i}/{num_thumbnails} at {timestamp:.2f}s")
            
            try:
                subprocess.run(cmd, check=True, capture_output=True)
                output_received(f"✓ Created: {output_file.name}")
            except subprocess.CalledProcessError as e:
                output_received(f"✗ Failed to create thumbnail {i}: {e}")
                
        output_received(f"Thumbnail generation complete! Check: {output_dir}")
        
    except subprocess.CalledProcessError as e:
        output_received(f"Error getting video duration: {e}")
    except Exception as e:
        output_received(f"Unexpected error: {e}")


if __name__ == "__main__":
    # This will be called when the script is executed directly
    # The main app will pass the required parameters
    pass
