import cv2

def separate_channels(image_bgr):
    
    B, G, R = cv2.split(image_bgr)

    return R, G, B

# or this code 

# import numpy as np
# import matplotlib.pyplot as plt
# from PIL import Image
# img = Image.open("image.png")
# M = np.asarray(img)
# plt.figure(figsize=(12, 6))
# plt.subplot(131)
# plt.imshow(M[:, :, 0], cmap='grey', vmin=0, vmax=255)
# plt.title("Red Channel")
# plt.subplot(132)
# plt.imshow(M[:, :, 1], cmap='Greens', vmin=0, vmax=255)
# plt.title("Green Channel")
# plt.subplot(133)
# plt.imshow(M[:, :, 2], cmap='Blues', vmin=0, vmax=255)
# plt.title("Blue Channel")
# plt.show()