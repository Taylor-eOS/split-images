import os
from PIL import Image

folder = "input"

def get_jpg_files(folder_path):
    files = []
    for name in os.listdir(folder_path):
        if name.lower().endswith(('.jpg', '.jpeg', 'png')):
            files.append(name)
    return files

def split_image(image_path):
    img = Image.open(image_path)
    width, height = img.size
    mid_x = width // 2
    mid_y = height // 2
    top_left = img.crop((0, 0, mid_x, mid_y))
    top_right = img.crop((mid_x, 0, width, mid_y))
    bottom_left = img.crop((0, mid_y, mid_x, height))
    bottom_right = img.crop((mid_x, mid_y, width, height))
    return top_left, top_right, bottom_left, bottom_right

def save_quadrants(image_path, quadrants, output_folder):
    base_name = os.path.splitext(os.path.basename(image_path))[0]
    suffixes = ['top_left', 'top_right', 'bottom_left', 'bottom_right']
    for quadrant, suffix in zip(quadrants, suffixes):
        out_path = os.path.join(output_folder, f"{base_name}_{suffix}.jpg")
        quadrant.save(out_path, quality=95)

def process_folder(folder_path):
    jpg_files = get_jpg_files(folder_path)
    if not jpg_files:
        print("No files found in the given folder.")
        return
    output_folder = os.path.join(folder_path, "split_output")
    os.makedirs(output_folder, exist_ok=True)
    for name in jpg_files:
        image_path = os.path.join(folder_path, name)
        try:
            quadrants = split_image(image_path)
            save_quadrants(image_path, quadrants, output_folder)
            print(f"Processed: {name}")
        except Exception as e:
            print(f"Failed to process {name}: {e}")
    print(f"Done. Output saved to: {output_folder}")

process_folder(folder)
