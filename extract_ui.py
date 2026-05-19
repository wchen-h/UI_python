from PIL import Image
import numpy as np

# read images
img_black_path = r'/home/tuchenxi/.zeroclaw/workspace/python/pic/4_black.png'
img_white_path = r'/home/tuchenxi/.zeroclaw/workspace/python/pic/4_white.png'
img_vignet_path = r'/home/tuchenxi/.zeroclaw/workspace/python/pic/4_yunying.png'
img_rgb_path = r'/home/tuchenxi/.zeroclaw/workspace/python/pic/4_rgb.png'
img_alpha_path = r'/home/tuchenxi/.zeroclaw/workspace/python/pic/4_alpha.png'
img_black = Image.open(img_black_path).convert('RGB')
img_white = Image.open(img_white_path).convert('RGB')
img_vignet = Image.open(img_vignet_path).convert('RGB')

# convert to numpy array
black_array = np.array(img_black, dtype=np.float32) / 255.0
white_array = np.array(img_white, dtype=np.float32) / 255.0
vignet_array = np.array(img_vignet, dtype=np.float32) / 255.0

# compute difference
diff = white_array - black_array
diff_r = diff[:, :, 0]
diff_g = diff[:, :, 1]
diff_b = diff[:, :, 2]

# verify the differences are equal
tolerance = 1e-5
differences = np.abs(diff_r - diff_g) + np.abs(diff_g - diff_b)
max_diff = np.max(differences)
print(f'max diff: {max_diff}')
print(f'rgb channels equal: {max_diff < tolerance}')

# alpha
#alpha = (1 - diff_r)
alpha = (1- diff_r / vignet_array[:, :, 0])
alpha = np.clip(alpha, 1e-5, 1)
alpha_image = Image.fromarray((alpha * 255).astype(np.uint8))
alpha_image.save(img_alpha_path)

# rgb
r = black_array[:, :, 0] / alpha
g = black_array[:, :, 1] / alpha
b = black_array[:, :, 2] / alpha
rgb_array = np.dstack((r, g, b))
rgb_array = np.clip(rgb_array, 0 , 1)
rgb_image = Image.fromarray((rgb_array * 255).astype(np.uint8))
rgb_image.save(img_rgb_path)

print('Extraction done.')