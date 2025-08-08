# Image Converter to WebP

This project provides a simple Python script to convert images from various formats (JPG, PNG, BMP, TIFF) to the WebP format using the [Pillow](https://python-pillow.org/) library.

## Project Structure

```
convert.py
converted_webp/
images/
```

- `convert.py`: The main script for converting images.
- `images/`: Place your original images here.
- `converted_webp/`: Converted `.webp` images will be saved here.

## Requirements

- Python 3.x
- [Pillow](https://pypi.org/project/Pillow/)

## Installation

1. Clone or download this repository.
2. Install Pillow if you haven't already:

    ```sh
    pip install Pillow
    ```

## Usage

1. Place the images you want to convert inside the `images/` folder.
2. Run the conversion script:

    ```sh
    python convert.py
    ```

3. The converted `.webp` images will appear in the `converted_webp/` folder.

## Notes

- Supported input formats: `.jpg`, `.jpeg`, `.png`, `.bmp`, `.tiff`
- The script will skip files that do not match the supported extensions.

---

Feel free to modify the script or folder names as needed