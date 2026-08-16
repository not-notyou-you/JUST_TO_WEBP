# Image to WebP Converter

A versatile tool designed to easily convert various image formats into the highly optimized WebP format. It provides two convenient methods for conversion: a browser-based web interface and a Python command-line script for local batch processing.

## Features

* **Web Interface (index.html):** A fully client-side drag-and-drop interface. Supports batch selection and downloads all converted images bundled in a single ZIP archive.
* **Command Line Interface (run.py):** A Python script designed for bulk processing. It automatically processes files from an input directory, handles complex color modes (RGBA, Palette, etc.), and generates a detailed execution log.

## Supported Input Formats

JPG · JPEG · JFIF · PNG · BMP · GIF · WebP · ICO · TIFF · TIF · SVG · AVIF · HEIC · HEIF

## Project Structure

* `index.html` - The web application interface.
* `run.py` - The Python command-line conversion script.
* `INPUT/` - The designated directory to place source images for the CLI method.
* `OUTPUT/` - The directory where the CLI script saves the converted WebP images.
* `report.txt` - The execution log generated automatically by the CLI script.

## Usage Guide

### Method 1: Web Interface
1. Open `index.html` in any modern web browser.
2. Drag and drop your image files into the designated drop zone, or click to browse and select files.
3. Click the "Convert to WebP" button.
4. Wait for the processing to finish. The browser will automatically prompt you to download a `webp_results.zip` file containing your converted images.

### Method 2: Command Line Interface (CLI)
1. Ensure Python 3.x is installed on your system.
2. Install the required Python imaging library (Pillow):
   ```bash
   pip install Pillow
   ```
3. Create a folder named `INPUT` in the same directory as the script and place your source images inside it. (Folders within `INPUT` are also supported).
4. Run the script from your terminal or command prompt:
   ```bash
   python run.py
   ```
5. The converted files will be saved in a newly created `OUTPUT` directory, maintaining the original subfolder structure. You can review the conversion summary and status in `report.txt`.