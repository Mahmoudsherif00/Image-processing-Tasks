import cv2
import numpy as np

KERNEL_SHAPES = {
    "Ellipse": cv2.MORPH_ELLIPSE,
    "Rectangle": cv2.MORPH_RECT,
    "Cross": cv2.MORPH_CROSS,
}

DEFAULT_OPEN_SIZE = 5
DEFAULT_CLOSE_SIZE = 7


def create_structuring_kernel(shape="Ellipse", size=5):
    """Build an odd-sized OpenCV structuring element."""
    if shape not in KERNEL_SHAPES:
        raise ValueError(f"Unsupported kernel shape: {shape!r}")
    size = max(3, int(size))
    if size % 2 == 0:
        size += 1
    return cv2.getStructuringElement(KERNEL_SHAPES[shape], (size, size))


def restore_with_morphology(
    image_gray,
    operation="Opening + Closing",
    kernel_shape="Ellipse",
    open_size=DEFAULT_OPEN_SIZE,
    close_size=DEFAULT_CLOSE_SIZE,
):
    """Apply morphological restoration using OpenCV primitives."""
    if image_gray.ndim != 2:
        raise ValueError("Morphological restoration requires a 2D grayscale image.")

    stages = {}
    if operation == "Opening + Closing":
        k_open = create_structuring_kernel(kernel_shape, open_size)
        k_close = create_structuring_kernel(kernel_shape, close_size)
        opened = cv2.morphologyEx(image_gray, cv2.MORPH_OPEN, k_open)
        restored = cv2.morphologyEx(opened, cv2.MORPH_CLOSE, k_close)
        stages["After Opening"] = opened
    elif operation == "Opening":
        k_open = create_structuring_kernel(kernel_shape, open_size)
        restored = cv2.morphologyEx(image_gray, cv2.MORPH_OPEN, k_open)
    elif operation == "Closing":
        k_close = create_structuring_kernel(kernel_shape, close_size)
        restored = cv2.morphologyEx(image_gray, cv2.MORPH_CLOSE, k_close)
    elif operation == "Erosion":
        k_open = create_structuring_kernel(kernel_shape, open_size)
        restored = cv2.erode(image_gray, k_open, iterations=1)
    elif operation == "Dilation":
        k_close = create_structuring_kernel(kernel_shape, close_size)
        restored = cv2.dilate(image_gray, k_close, iterations=1)
    else:
        raise ValueError(f"Unsupported morphological operation: {operation!r}")

    return restored, stages


def segment_objects(restored_gray, invert=False):
    """Separate restored objects from background via Otsu thresholding and connected components."""
    thresh_flag = cv2.THRESH_BINARY_INV if invert else cv2.THRESH_BINARY
    thresh_val, binary_mask = cv2.threshold(
        restored_gray, 0, 255, thresh_flag + cv2.THRESH_OTSU
    )

    num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(binary_mask)
    num_objects = max(0, num_labels - 1)

    palette = [
        (56, 189, 248),
        (52, 211, 153),
        (251, 146, 60),
        (167, 139, 250),
        (244, 114, 182),
        (250, 204, 21),
    ]

    segmented_rgb = np.zeros((*restored_gray.shape, 3), dtype=np.uint8)
    for label_id in range(1, num_labels):
        color = palette[(label_id - 1) % len(palette)]
        segmented_rgb[labels == label_id] = color

    object_areas = [int(stats[i, cv2.CC_STAT_AREA]) for i in range(1, num_labels)]

    return {
        "threshold": float(thresh_val),
        "binary_mask": binary_mask,
        "num_objects": num_objects,
        "object_areas": object_areas,
        "segmented_rgb": segmented_rgb,
    }


def generate_degraded_shapes_sample(seed=42):
    """Generate a synthetic grayscale image with clean shapes and a degraded copy."""
    rng = np.random.default_rng(seed)
    height, width = 300, 400
    original = np.full((height, width), 30, dtype=np.uint8)

    cv2.circle(original, center=(95, 150), radius=55, color=215, thickness=-1)
    cv2.rectangle(original, pt1=(175, 85), pt2=(265, 215), color=215, thickness=-1)
    triangle = np.array([[335, 80], [285, 215], [385, 215]], dtype=np.int32)
    cv2.fillPoly(original, [triangle], color=215)

    noise = rng.normal(0, 8, original.shape)
    degraded = np.clip(original.astype(np.float32) + noise, 0, 255).astype(np.uint8)

    for _ in range(180):
        x = int(rng.integers(0, width - 3))
        y = int(rng.integers(0, height - 3))
        s = int(rng.choice([1, 2, 3]))
        degraded[y:y + s, x:x + s] = 245

    for _ in range(220):
        x = int(rng.integers(0, width - 3))
        y = int(rng.integers(0, height - 3))
        s = int(rng.choice([2, 3]))
        degraded[y:y + s, x:x + s] = 25

    cv2.line(degraded, (50, 150), (140, 150), color=30, thickness=3)
    cv2.line(degraded, (220, 80), (220, 220), color=30, thickness=3)
    cv2.line(degraded, (300, 165), (370, 165), color=30, thickness=3)

    return original, degraded
