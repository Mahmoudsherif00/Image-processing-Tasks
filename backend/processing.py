import io
import time
import base64
import numpy as np
from PIL import Image
import cv2
from skimage.filters import gaussian

# Import approved task functions directly from tasks package
from tasks.task_01_color_processing.grayscale import convert_to_grayscale, Weight_Red, Weight_Green, Weight_Blue
from tasks.task_01_color_processing.rgb_separation import separate_channels
from tasks.task_02_arithmetic.arithmetic import apply_operation, average_brightness
from tasks.task_03_solarization.solarization import solarize
from tasks.task_04_channel_elimination.channel_elimination import eliminate_channel
from tasks.task_05_histogram.histogram import stretch_histogram
from tasks.task_06_noise_reduction.noise import add_salt_and_pepper_noise
from tasks.task_06_noise_reduction.smoothing import apply_median_filter
from tasks.task_06_noise_reduction.snr import calculate_snr
from tasks.task_07_sharpening.sharpening import enhance_details, gaussian_blur, laplacian_sharpening
from tasks.task_08_edge_detection.edge_detection import detect_edges
from tasks.task_09_morphology_segmentation.morphology_segmentation import (
    restore_with_morphology,
    segment_objects,
)

def decode_image_bytes(image_bytes: bytes):
    """
    Decodes raw image bytes into:
    - pil_img: PIL Image in RGB mode
    - np_rgb: NumPy uint8 array [H, W, 3]
    - np_bgr: NumPy uint8 array [H, W, 3] (OpenCV)
    - np_gray_float: NumPy float64 array [0, 1] [H, W] (using approved weighted grayscale)
    """
    pil_img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    np_rgb = np.array(pil_img, dtype=np.uint8)
    np_bgr = cv2.cvtColor(np_rgb, cv2.COLOR_RGB2BGR)

    # Use approved weighted grayscale formula (0.299R + 0.587G + 0.114B) normalized to [0, 1]
    np_gray_weighted = convert_to_grayscale(np_rgb)
    np_gray_float = np_gray_weighted / 255.0
    return pil_img, np_rgb, np_bgr, np_gray_float

def encode_image_to_base64_png(image_arr: np.ndarray) -> str:
    """Encodes a numpy image (uint8, float [0,1], float [0,255], or bool) into base64 PNG string."""
    if image_arr.dtype == bool:
        export_arr = (image_arr.astype(np.uint8)) * 255
    elif np.issubdtype(image_arr.dtype, np.floating):
        # If values are in [0, 1] (or close due to Laplacian subtraction)
        if image_arr.max() <= 1.5:
            clipped = np.clip(image_arr, 0.0, 1.0)
            export_arr = (clipped * 255.0).astype(np.uint8)
        else:
            # Already in 0..255 float range (e.g. weighted grayscale)
            export_arr = np.clip(image_arr, 0.0, 255.0).astype(np.uint8)
    else:
        export_arr = np.clip(image_arr, 0, 255).astype(np.uint8)

    if export_arr.ndim == 2:
        pil_out = Image.fromarray(export_arr, mode="L")
    elif export_arr.ndim == 3 and export_arr.shape[2] == 3:
        pil_out = Image.fromarray(export_arr, mode="RGB")
    elif export_arr.ndim == 3 and export_arr.shape[2] == 4:
        pil_out = Image.fromarray(export_arr, mode="RGBA")
    else:
        raise ValueError(f"Unsupported image shape for export: {export_arr.shape}")

    buffer = io.BytesIO()
    pil_out.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")

def execute_task(task_id: int, image_bytes: bytes, params: dict):
    """
    Executes one of the 8 approved tasks, keeping original image untouched.
    Measures real execution time and produces authentic calculated statistics.
    """
    pil_img, np_rgb, np_bgr, np_gray_float = decode_image_bytes(image_bytes)
    h, w = np_rgb.shape[:2]
    orig_dims = f"{w} × {h}"

    start_time = time.perf_counter()
    analysis = {
        "Original Dimensions": orig_dims,
        "Original Channels": f"{np_rgb.shape[2]} (RGB)",
        "Original Min / Max": f"{int(np_rgb.min())} / {int(np_rgb.max())}",
        "Original Mean": f"{float(np_rgb.mean()):.2f}",
    }
    intermediate_images = {}
    histogram_data = None

    if task_id == 1:
        # Task 1: Color Processing
        op = params.get("operation", "Weighted Grayscale")
        if op == "Weighted Grayscale":
            gray_raw = convert_to_grayscale(np_rgb)
            result_arr = np.clip(gray_raw, 0, 255).astype(np.uint8)
            analysis["Operation"] = f"Weighted Grayscale ({Weight_Red}R + {Weight_Green}G + {Weight_Blue}B)"
            analysis["Processed Dimensions"] = f"{result_arr.shape[1]} × {result_arr.shape[0]}"
            analysis["Grayscale Luminance Range"] = f"{float(result_arr.min()):.1f} – {float(result_arr.max()):.1f}"
        elif op in ("Separate Channels", "Red Channel", "Green Channel", "Blue Channel"):
            R, G, B = separate_channels(np_bgr)
            if op == "Red Channel":
                result_arr = R
                analysis["Operation"] = "OpenCV cv2.split -> Red Channel"
            elif op == "Green Channel":
                result_arr = G
                analysis["Operation"] = "OpenCV cv2.split -> Green Channel"
            elif op == "Blue Channel":
                result_arr = B
                analysis["Operation"] = "OpenCV cv2.split -> Blue Channel"
            else:
                result_arr = np.hstack([R, G, B])
                analysis["Operation"] = "OpenCV cv2.split -> R | G | B Tiled"
            analysis["Extracted Channel Shape"] = f"{result_arr.shape[1]} × {result_arr.shape[0]}"
        else:
            gray_raw = convert_to_grayscale(np_rgb)
            result_arr = np.clip(gray_raw, 0, 255).astype(np.uint8)
            analysis["Operation"] = "Weighted Grayscale"

    elif task_id == 2:
        # Task 2: Arithmetic Operations
        op = params.get("operation", "Addition")
        val = float(params.get("value", 80 if op == "Addition" else (50 if op == "Subtraction" else (1.5 if op == "Multiplication" else 2))))
        result_arr = apply_operation(np_rgb, op, val)
        orig_bright = average_brightness(np_rgb)
        new_bright = average_brightness(result_arr)
        analysis["Operation"] = f"{op} (Value: {val})"
        analysis["Original Brightness"] = f"{orig_bright:.2f}"
        analysis["Processed Brightness"] = f"{new_bright:.2f}"
        analysis["Brightness Delta"] = f"{new_bright - orig_bright:+.2f}"

    elif task_id == 3:
        # Task 3: Solarization
        thresh = int(params.get("threshold", 128))
        result_arr = solarize(np_rgb, threshold=thresh)
        inverted_count = int(np.sum(np_rgb < thresh))
        total_pixels = int(np_rgb.size)
        analysis["Operation"] = f"Solarization (Threshold: {thresh})"
        analysis["Threshold Value"] = str(thresh)
        analysis["Inverted Sub-pixels"] = f"{inverted_count:,} / {total_pixels:,} ({inverted_count / total_pixels * 100:.1f}%)"

    elif task_id == 4:
        # Task 4: Channel Elimination
        ch_name = params.get("channel", "Red")
        ch_idx = {"Red": 0, "Green": 1, "Blue": 2}.get(ch_name, 0)
        result_arr = eliminate_channel(np_rgb, channel=ch_idx)
        sum_orig = float(np_rgb.sum())
        rem_energy = (float(result_arr.sum()) / sum_orig * 100.0) if sum_orig > 0 else 0.0
        analysis["Operation"] = f"Eliminate {ch_name} Channel (Index {ch_idx} = 0)"
        analysis["Remaining Energy"] = f"{rem_energy:.1f}% of original"

    elif task_id == 5:
        # Task 5: Histogram Enhancement (Histogram Stretching)
        mode = params.get("mode", "Per-Channel RGB (Recommended)")
        try:
            clip_pct = float(params.get("clip_percentile", 0.0))
        except (ValueError, TypeError):
            clip_pct = 0.0
        clip_pct = max(0.0, min(clip_pct, 10.0))

        def _apply_stretch(arr_2d):
            if clip_pct > 0.0:
                lo = np.percentile(arr_2d, clip_pct)
                hi = np.percentile(arr_2d, 100.0 - clip_pct)
                if hi > lo:
                    arr_2d = np.clip(arr_2d, lo, hi)
            return stretch_histogram(arr_2d)

        orig_spread = int(np_rgb.max()) - int(np_rgb.min())
        # Show the original intensity distribution so the enhancement choice is visible.
        histogram_source = convert_to_grayscale(np_rgb).astype(np.uint8)
        histogram_data = np.histogram(histogram_source, bins=64, range=(0, 256))[0].tolist()
        analysis["Histogram Bins"] = "64 grayscale intensity bins (0–255)"
        analysis["Brightness Before"] = f"{float(histogram_source.mean()):.2f}"

        if "Weighted Grayscale" in mode:
            gray_raw = convert_to_grayscale(np_rgb)
            gray_u8 = np.clip(gray_raw, 0, 255).astype(np.uint8)
            result_arr = _apply_stretch(gray_u8)
            analysis["Operation"] = f"Histogram Stretching on Weighted Grayscale (Clip: {clip_pct}%)"
            analysis["Grayscale Range (Before)"] = f"[{gray_u8.min()}, {gray_u8.max()}]"
            analysis["Grayscale Range (After)"] = f"[{result_arr.min()}, {result_arr.max()}]"
        elif "Global" in mode:
            target = np_rgb.copy()
            if clip_pct > 0.0:
                lo = np.percentile(target, clip_pct)
                hi = np.percentile(target, 100.0 - clip_pct)
                if hi > lo:
                    target = np.clip(target, lo, hi)
            result_arr = stretch_histogram(target)
            analysis["Operation"] = f"Global RGB Histogram Stretching (Clip: {clip_pct}%)"
        else:
            # Per-Channel RGB (Recommended)
            r_str = _apply_stretch(np_rgb[:, :, 0])
            g_str = _apply_stretch(np_rgb[:, :, 1])
            b_str = _apply_stretch(np_rgb[:, :, 2])
            result_arr = np.stack([r_str, g_str, b_str], axis=2)
            analysis["Operation"] = f"Per-Channel RGB Histogram Stretching (Clip: {clip_pct}%)"
            analysis["Red Channel Before / After"] = f"[{np_rgb[:,:,0].min()}, {np_rgb[:,:,0].max()}] → [{r_str.min()}, {r_str.max()}]"
            analysis["Green Channel Before / After"] = f"[{np_rgb[:,:,1].min()}, {np_rgb[:,:,1].max()}] → [{g_str.min()}, {g_str.max()}]"
            analysis["Blue Channel Before / After"] = f"[{np_rgb[:,:,2].min()}, {np_rgb[:,:,2].max()}] → [{b_str.min()}, {b_str.max()}]"

        new_spread = int(result_arr.max()) - int(result_arr.min())
        analysis["Brightness After"] = f"{float(result_arr.mean()):.2f}"
        analysis["Original Dynamic Range"] = f"[{np_rgb.min()}, {np_rgb.max()}] (Spread: {orig_spread})"
        analysis["Stretched Dynamic Range"] = f"[{result_arr.min()}, {result_arr.max()}] (Spread: {new_spread})"

        if orig_spread == 255 and clip_pct == 0.0:
            analysis["Dynamic Range Status"] = "Full [0, 255] Range Already Active (Try Clip Margin or Per-Channel)"
        else:
            spread_gain = new_spread - orig_spread
            analysis["Dynamic Range Expansion"] = f"+{spread_gain} values ({spread_gain / 255.0 * 100:.1f}% gain)"

    elif task_id == 6:
        # Task 6: Noise Reduction
        k_size = int(params.get("kernel_size", 3))
        if k_size % 2 == 0:
            k_size += 1

        noisy = add_salt_and_pepper_noise(np_gray_float)
        filtered = apply_median_filter(noisy, size=k_size)
        intermediate_images["Noisy Image (before smoothing)"] = encode_image_to_base64_png(noisy)
        snr_before, snr_after = calculate_snr(np_gray_float, noisy, filtered)
        result_arr = np.clip(filtered * 255.0, 0, 255).astype(np.uint8)

        analysis["Operation"] = f"Salt & Pepper (5%/5%) + Median Filter (Square {k_size}×{k_size})"
        analysis["Kernel Size"] = f"{k_size}×{k_size}"
        analysis["SNR Before Filtering"] = f"{snr_before:.2f} dB"
        analysis["SNR After Filtering"] = f"{snr_after:.2f} dB"
        analysis["SNR Improvement (Gain)"] = f"{snr_after - snr_before:+.2f} dB"

    elif task_id == 7:
        # Task 7: Detail Enhancement / Weighted Gaussian Filter
        op = params.get("operation", "Gaussian Blur + Laplacian Sharpening")
        raw_sigma = params.get("sigma", 3.0)
        try:
            sigma = float(raw_sigma)
        except (ValueError, TypeError):
            sigma = 3.0
        sigma = max(0.1, min(sigma, 50.0))

        if op == "Gaussian Blur":
            # Direct weighted Gaussian filter
            blurred = gaussian_blur(np_gray_float, sigma=sigma)
            result_arr = np.clip(blurred * 255.0, 0, 255).astype(np.uint8)
            intermediate_images["Blurred Image"] = encode_image_to_base64_png(result_arr)
            analysis["Operation"] = f"Gaussian Filter / Blur (σ={sigma})"
            analysis["Gaussian Sigma (σ)"] = f"{sigma}"
            analysis["Filter Method"] = "Weighted Gaussian Convolution"
        elif op == "Laplacian Sharpening":
            blurred = gaussian_blur(np_gray_float, sigma=sigma)
            sharpened = laplacian_sharpening(blurred)
            intermediate_images["Blurred Image"] = encode_image_to_base64_png(blurred)
            sharpened_output = sharpened if np.issubdtype(sharpened.dtype, np.integer) else sharpened * 255.0
            result_arr = np.clip(sharpened_output, 0, 255).astype(np.uint8)
            analysis["Operation"] = f"Laplacian Sharpening (after σ={sigma} Gaussian Blur)"
            analysis["Gaussian Sigma (σ)"] = f"{sigma}"
        else:
            blurred, sharpened = enhance_details(np_gray_float, sigma=sigma)
            intermediate_images["Blurred Image"] = encode_image_to_base64_png(blurred)
            sharpened_output = sharpened if np.issubdtype(sharpened.dtype, np.integer) else sharpened * 255.0
            result_arr = np.clip(sharpened_output, 0, 255).astype(np.uint8)
            analysis["Operation"] = f"Gaussian Blur (σ={sigma}) + Laplacian Sharpening"
            analysis["Gaussian Sigma (σ)"] = f"{sigma}"
            analysis["Sharpened Min / Max"] = f"{float(sharpened.min()):.3f} / {float(sharpened.max()):.3f}"

    elif task_id == 8:
        # Task 8: Edge Detection
        raw_sigma = params.get("sigma", 1.0)
        try:
            sigma = float(raw_sigma)
        except (ValueError, TypeError):
            sigma = 1.0
        sigma = max(0.1, min(sigma, 10.0))

        edges = detect_edges((np_gray_float * 255.0).astype(np.uint8), sigma=sigma)
        result_arr = (edges.astype(np.uint8)) * 255
        edge_pixel_count = int(np.sum(edges))
        total_pixels = int(edges.size)
        analysis["Operation"] = f"Canny Edge Detection (σ={sigma})"
        analysis["Canny Sigma (σ)"] = f"{sigma}"
        analysis["Detected Edge Pixels"] = f"{edge_pixel_count:,} ({edge_pixel_count / total_pixels * 100:.2f}%)"

    elif task_id == 9:
        # Task 9: Image Restoration Using Morphology & Image Segmentation
        operation = params.get("operation", "Opening + Closing")
        kernel_shape = params.get("kernel_shape", "Ellipse")
        open_size = int(params.get("open_size", 5))
        close_size = int(params.get("close_size", 7))
        if open_size % 2 == 0:
            open_size += 1
        if close_size % 2 == 0:
            close_size += 1
        polarity = params.get("polarity", "Bright Objects (Standard)")
        output_mode = params.get("output_mode", "Restore & Segment (Colored)")
        invert_mask = "Dark" in polarity

        gray_u8 = np.clip(np_gray_float * 255.0, 0, 255).astype(np.uint8)
        restored_gray, stages = restore_with_morphology(
            gray_u8,
            operation=operation,
            kernel_shape=kernel_shape,
            open_size=open_size,
            close_size=close_size,
        )
        seg = segment_objects(restored_gray, invert=invert_mask)

        for stage_name, stage_arr in stages.items():
            intermediate_images[stage_name] = encode_image_to_base64_png(stage_arr)
        intermediate_images["Restored Grayscale"] = encode_image_to_base64_png(restored_gray)
        intermediate_images["Otsu Binary Mask"] = encode_image_to_base64_png(seg["binary_mask"])

        if output_mode == "Morphological Restoration Only":
            result_arr = restored_gray
        elif output_mode == "Otsu Binary Mask":
            result_arr = seg["binary_mask"]
        else:
            result_arr = seg["segmented_rgb"]

        fg_pixels = int(np.count_nonzero(seg["binary_mask"]))
        total_pixels = int(seg["binary_mask"].size)
        areas = seg["object_areas"]
        mean_area = f"{np.mean(areas):,.1f} px" if areas else "0 px"

        analysis["Operation"] = f"{operation} → Otsu & Connected Components"
        analysis["Kernel Shape"] = kernel_shape
        analysis["Kernel Sizes (Open / Close)"] = f"{open_size}×{open_size} / {close_size}×{close_size}"
        analysis["Otsu Threshold"] = f"{seg['threshold']:.1f}"
        analysis["Detected Objects"] = f"{seg['num_objects']}"
        analysis["Foreground Coverage"] = f"{fg_pixels / total_pixels * 100:.2f}% ({fg_pixels:,} px)"
        analysis["Mean Object Area"] = mean_area

    else:
        raise ValueError(f"Invalid task_id: {task_id}")

    elapsed_ms = (time.perf_counter() - start_time) * 1000.0
    analysis["Processing Time"] = f"{elapsed_ms:.2f} ms"
    analysis["Processed Dimensions"] = f"{result_arr.shape[1] if result_arr.ndim > 1 else w} × {result_arr.shape[0]}"
    analysis["Processed Mean"] = f"{float(result_arr.mean()):.2f}"

    base64_result = encode_image_to_base64_png(result_arr)

    return {
        "task_id": task_id,
        "image": base64_result,
        "analysis": analysis,
        "elapsed_ms": elapsed_ms,
        "processed_arr": result_arr,
        "original_arr": np_rgb,
        "intermediate_images": intermediate_images,
        "histogram": histogram_data
    }
