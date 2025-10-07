import sys
import os
from PIL import Image, ImageSequence
import shutil

def rgb_to_hex(r, g, b):
    return f"{r:02x}{g:02x}{b:02x}"

def calculate_height(r, g, b):
    avg = (r + g + b) / 3
    return int(avg)

def image_to_txt(image, output_txt_path):
    image = image.convert("RGB")
    width, height = image.size
    with open(output_txt_path, 'w') as f:
        for y in range(height):
            row_data = []
            for x in range(width):
                r, g, b = image.getpixel((x, y))
                height_value = calculate_height(r, g, b)
                hex_color = rgb_to_hex(r, g, b)
                row_data.append(f"{height_value},0x{hex_color}")
            f.write("  ".join(row_data) + "\n")
    print(f"Data saved to {output_txt_path}")

def process_gif(image_path):
    img = Image.open(image_path)
    output_dir = "output"
    if os.path.exists(output_dir):
        shutil.rmtree(output_dir)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    for frame_index, frame in enumerate(ImageSequence.Iterator(img)):
        output_txt_path = os.path.join(output_dir, f"{frame_index}.fdf")
        image_to_txt(frame, output_txt_path)

def process_image(image_path):
    img = Image.open(image_path)
    output_txt_path = "output.fdf"
    image_to_txt(img, output_txt_path)

def main():
    if len(sys.argv) != 2:
        print("Usage: python script_name.py <image_path>")
        sys.exit(1)
    image_path = sys.argv[1]
    if image_path.lower().endswith(".gif"):
        process_gif(image_path)
    else:
        process_image(image_path)

if __name__ == "__main__":
    main()
