import sys
from PIL import Image

def rgb_to_hex(r, g, b):
    return f"{r:02x}{g:02x}{b:02x}"

def calculate_height(r, g, b):
    avg = (r + g + b) / 3
    return int(avg)

def image_to_txt(image_path, output_txt_path):
    img = Image.open(image_path)
    width, height = img.size
    
    with open(output_txt_path, 'w') as f:
        for y in range(height):
            row_data = []
            for x in range(width):
                r, g, b = img.getpixel((x, y))[:3]
                height_value = calculate_height(r, g, b)
                hex_color = rgb_to_hex(r, g, b)
                row_data.append(f"{height_value},0x{hex_color}")
            f.write("  ".join(row_data) + "\n")
    
    print(f"Data saved to {output_txt_path}")

def main():
    if len(sys.argv) != 2:
        print("Usage: python script_name.py <image_path>")
        sys.exit(1)
    
    image_path = sys.argv[1]
    
    output_txt_path = "output.fdf"
    
    image_to_txt(image_path, output_txt_path)

if __name__ == "__main__":
    main()
