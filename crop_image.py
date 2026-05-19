from PIL import Image
import os
from typing import Tuple, List

def crop_image_region(image: Image.Image, coords: Tuple[Tuple[int, int], Tuple[int, int]]) -> Image.Image:
    left, top = coords[0]
    right, bottom = coords[1]
    crop_box = (left, top, right, bottom)
    return image.crop(crop_box)

def save_image(image: Image.Image, original_name: str, coord: Tuple[int, int], output_dir: str) -> str:
    os.makedirs(output_dir, exist_ok=True)
    filename = f"{original_name}_{coord[0]}_{coord[1]}.png"
    output_path = os.path.join(output_dir, filename)
    image.save(output_path)
    return output_path

def process_image(image_path: str, areas: List[Tuple[Tuple[int, int], Tuple[int, int]]], output_dir: str) -> List[str]:
    img = Image.open(image_path)
    original_name = os.path.splitext(os.path.basename(image_path))[0]
    saved_files = []

    for area in areas:
        cropped_image = crop_image_region(img, area)
        saved_path = save_image(cropped_image, original_name, area[0], output_dir)
        saved_files.append(saved_path)

    return saved_files

if __name__ == "__main__":
    base_dir = r"/home/tuchenxi/.zeroclaw/workspace/python/pic"
    output_dir = os.path.join(base_dir, "cropped_images")
    
    rgb_img_path = os.path.join(base_dir, "only_word_1.png")
    alpha_img_path = os.path.join(base_dir, "4_alpha.png")

    areas = [
        ((537,494), (1804,594))
        #((329,458), (492,500)),
        #((1951,250), (2097,290))
        #((1965,295), (2130,333)),
        #((1954,30), (2180,280))
    ]

    print("Start crop rgb.")
    rgb_files = process_image(rgb_img_path, areas, output_dir)
    print(f"Saved {len(rgb_files)} images: {rgb_files}")

    # print("Start crop alpha.")
    # alpha_files = process_image(alpha_img_path, areas, output_dir)
    # print(f"Saved {len(alpha_files)} images: {alpha_files}")

    print("Finish.")