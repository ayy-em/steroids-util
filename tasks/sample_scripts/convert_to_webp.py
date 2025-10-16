#!/usr/bin/env python3
"""Convert images to WebP format using Pillow."""

import sys
from pathlib import Path
from PIL import Image


def convert_to_webp(input_file: Path, output_received, config_manager):
    """Convert image to WebP format."""
    if not input_file or not input_file.exists():
        output_received("Error: No input file provided or file does not exist")
        return
        
    # Check if it's an image file
    image_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'}
    if input_file.suffix.lower() not in image_extensions:
        output_received(f"Error: {input_file.suffix} is not a supported image format")
        return
        
    try:
        output_received(f"Converting {input_file.name} to WebP...")
        
        # Open the image
        with Image.open(input_file) as img:
            # Convert to RGB if necessary (for PNG with transparency)
            if img.mode in ('RGBA', 'LA', 'P'):
                # Create white background
                background = Image.new('RGB', img.size, (255, 255, 255))
                if img.mode == 'P':
                    img = img.convert('RGBA')
                background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                img = background
            elif img.mode != 'RGB':
                img = img.convert('RGB')
                
            # Create output filename
            output_file = input_file.parent / f"{input_file.stem}.webp"
            
            # Save as WebP with high quality
            img.save(output_file, 'WebP', quality=90, optimize=True)
            
            # Get file sizes for comparison
            original_size = input_file.stat().st_size
            new_size = output_file.stat().st_size
            compression_ratio = (1 - new_size / original_size) * 100
            
            output_received(f"✓ Conversion complete!")
            output_received(f"Original: {original_size:,} bytes")
            output_received(f"WebP: {new_size:,} bytes")
            output_received(f"Compression: {compression_ratio:.1f}% smaller")
            output_received(f"Output: {output_file.name}")
            
    except Exception as e:
        output_received(f"Error converting image: {e}")


if __name__ == "__main__":
    # This will be called when the script is executed directly
    # The main app will pass the required parameters
    pass
