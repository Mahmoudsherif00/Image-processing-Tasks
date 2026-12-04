import cv2
import numpy as np

Gaussian_sigma = 3


def gaussian_blur(image, sigma=Gaussian_sigma):
    kernel_size = 0

    return cv2.GaussianBlur(
        image,
        (kernel_size, kernel_size),
        sigmaX=sigma
    )


def laplacian_sharpening(blurred_image):
    source = np.asarray(blurred_image)
    laplacian = cv2.Laplacian(
        source,
        cv2.CV_64F
    )

    sharpened_image = source.astype(np.float64) - laplacian
    if np.issubdtype(source.dtype, np.floating):
        return np.clip(sharpened_image, 0, 1.0).astype(source.dtype)

    return np.clip(sharpened_image, 0, 255).astype(source.dtype)


def enhance_details(image, sigma=Gaussian_sigma):
    blurred_image = gaussian_blur(image, sigma)
    sharpened_image = laplacian_sharpening(blurred_image)

    return blurred_image, sharpened_image
