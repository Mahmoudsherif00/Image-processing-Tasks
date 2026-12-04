
import cv2

c_sigma = 1


def detect_edges(image, sigma=c_sigma):
    blurred_image = cv2.GaussianBlur(image, (0, 0), sigma)

    edges = cv2.Canny(blurred_image, 100, 200)

    return edges > 0
