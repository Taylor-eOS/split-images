import os
from PIL import Image, ImageOps

SCRIPT_FOLDER = os.path.dirname(os.path.abspath(__file__)) #not in use
DESKTOP_FOLDER = os.path.expanduser("~/Desktop")
MAX = 16

def ask_folder():
    input_folder = DESKTOP_FOLDER
    while True:
        entry = input(f"Input folder ({input_folder}): ").strip().strip("'\"")
        if not entry:
            return input_folder
        folder_path = os.path.expanduser(entry)
        if os.path.isdir(folder_path):
            return folder_path
        print("Folder does not exist.")

def ask_parts(axis):
    while True:
        entry = input(f"Number of parts along {axis}: ").strip()
        int_entry = int(entry)
        if entry.isdecimal() and int_entry > 0 and int_entry < MAX + 1:
            return int_entry
        print(f"Enter a whole number between 1 and {MAX}.")

def get_jpg_files(folder_path):
    files = []
    for name in sorted(os.listdir(folder_path)):
        if name.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            files.append(name)
    return files

def split_image(image_path, parts_x, parts_y):
    with Image.open(image_path) as source:
        img = ImageOps.exif_transpose(source).convert("RGB")
    width, height = img.size
    if parts_x > width or parts_y > height:
        raise ValueError(f"image is only {width}x{height} pixels")
    tiles = []
    for row in range(parts_y):
        top = row * height // parts_y
        bottom = (row + 1) * height // parts_y
        for col in range(parts_x):
            left = col * width // parts_x
            right = (col + 1) * width // parts_x
            tiles.append((row + 1, col + 1, img.crop((left, top, right, bottom))))
    return tiles

def save_tiles(image_path, tiles, output_folder):
    base_name = os.path.splitext(os.path.basename(image_path))[0]
    for row, col, tile in tiles:
        out_path = os.path.join(output_folder, f"{base_name}_y{row:02d}_x{col:02d}.jpg")
        tile.save(out_path, quality=95)

def process_folder(folder_path, parts_x, parts_y):
    jpg_files = get_jpg_files(folder_path)
    if not jpg_files:
        print("No files found in the given folder.")
        return
    output_folder = folder_path
    os.makedirs(output_folder, exist_ok=True)
    for name in jpg_files:
        image_path = os.path.join(folder_path, name)
        try:
            tiles = split_image(image_path, parts_x, parts_y)
            save_tiles(image_path, tiles, output_folder)
            print(f"Processed: {name}")
        except Exception as e:
            print(f"Failed to process {name}: {e}")
    print(f"Done. Output saved to: {output_folder}")

def main():
    folder_path = ask_folder()
    parts_x = ask_parts("X")
    parts_y = ask_parts("Y")
    process_folder(folder_path, parts_x, parts_y)

if __name__ == "__main__":
    main()
