# UI_python — UI Image Extraction Tools

Python scripts for extracting UI elements (RGB + alpha) from black/white background screenshots, used as input for the Vulkan rendering pipeline.

## Scripts

### `extract_ui.py` — Alpha Extraction (Difference Matting)

Extracts UI alpha channel and clean RGB from two screenshots: one with UI on black background, one with UI on white background.

**Algorithm:**
1. Load black & white background screenshots (`*_black.png`, `*_white.png`)
2. Compute per-pixel difference: `diff = white - black`
3. Extract alpha: `alpha = 1 - diff_r / vignet_r` (optionally corrected by vignetting)
4. Recover clean RGB: `rgb = black / alpha`
5. Save as `*_alpha.png` (grayscale) and `*_rgb.png` (color)

**Dependencies:** Pillow, numpy

**Usage:**
```bash
# Edit paths inside the script to point to your black/white images
python3 extract_ui.py
```

### `crop_image.py` — Region Cropping

Crops rectangular regions from an image, used to isolate individual UI elements from the extracted RGB/alpha images.

**Usage:**
```bash
# Edit `areas` list and image paths inside the script
python3 crop_image.py
```

## Workflow

```
1. Screenshot UI on black background → 1_black.png
2. Screenshot UI on white background → 1_white.png
3. python3 extract_ui.py           → 1_alpha.png, 1_rgb.png
4. python3 crop_image.py           → cropped_images/1_rgb_x_y.png
                                      cropped_images/1_alpha_x_y.png
5. Use cropped_images/ in Vulkan renderer
```

## Directory Structure

```
python/
├── extract_ui.py        # Alpha extraction script
├── crop_image.py        # Region cropping script
├── pic/                 # Input & output images
│   ├── *_black.png      # UI on black background
│   ├── *_white.png      # UI on white background
│   ├── *_alpha.png      # Extracted alpha (grayscale)
│   ├── *_rgb.png        # Extracted clean RGB
│   └── cropped_images/  # Cropped individual UI elements
│       ├── *_rgb_*.png
│       └── *_alpha_*.png
└── README.md
```
