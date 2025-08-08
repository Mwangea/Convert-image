from PIL import Image
import os

# Set the input and output directories
input_folder = 'images/'          # your folder with original images
output_folder = 'converted_webp/' # output folder for .webp images

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Allowed input image extensions
valid_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff')

# Loop through all files in the input folder
for filename in os.listdir(input_folder):
    if filename.lower().endswith(valid_extensions):
        file_path = os.path.join(input_folder, filename)
        img = Image.open(file_path).convert("RGB")

        # Save as WebP
        webp_filename = os.path.splitext(filename)[0] + '.webp'
        output_path = os.path.join(output_folder, webp_filename)
        img.save(output_path, 'webp')

        print(f"Converted: {filename} → {webp_filename}")
