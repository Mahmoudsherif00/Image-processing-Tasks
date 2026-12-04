import cv2
import numpy as np

Median_kernel = 3


def apply_median_filter(noisy_image, size=Median_kernel):
    image = np.asarray(noisy_image)
  
    if np.issubdtype(image.dtype, np.floating):
        scale = 255.0 if image.size and float(np.nanmax(image)) <= 1.0 else 1.0
        filtered = cv2.medianBlur(np.clip(image * scale, 0, 255).astype(np.uint8), size)
        return filtered.astype(image.dtype) / scale
    return cv2.medianBlur(image, size)