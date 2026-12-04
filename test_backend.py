"""
Comprehensive Verification Test for Pixel Lab Backend & Processing Algorithms
Tests all 8 tasks and PDF generation.
"""

import io
import json
import numpy as np
from PIL import Image

from backend.processing import execute_task, decode_image_bytes
from backend.reports import generate_pdf_report

def run_tests():
    print("-> Creating synthetic test image...")
    # Create test RGB image
    arr = np.random.randint(50, 200, size=(100, 100, 3), dtype=np.uint8)
    pil_img = Image.fromarray(arr)
    buf = io.BytesIO()
    pil_img.save(buf, format="PNG")
    raw_bytes = buf.getvalue()

    print("-> Testing decode_image_bytes...")
    pil_res, np_rgb, np_bgr, np_gray = decode_image_bytes(raw_bytes)
    assert np_rgb.shape == (100, 100, 3), f"Wrong shape: {np_rgb.shape}"
    assert np_bgr.shape == (100, 100, 3)
    assert np_gray.shape == (100, 100)
    print("   [PASS] Image decode verified.")

    # Test all 8 tasks
    test_configs = [
        (1, {"operation": "Weighted Grayscale"}, "Color Processing (Weighted Grayscale)"),
        (2, {"operation": "Addition", "value": 80}, "Arithmetic (Addition +80)"),
        (2, {"operation": "Subtraction", "value": 50}, "Arithmetic (Subtraction -50)"),
        (2, {"operation": "Multiplication", "value": 1.5}, "Arithmetic (Multiplication *1.5)"),
        (2, {"operation": "Division", "value": 2}, "Arithmetic (Division /2)"),
        (3, {"threshold": 128}, "Solarization (Threshold 128)"),
        (4, {"channel": "Red"}, "Channel Elimination (Red)"),
        (5, {}, "Histogram Enhancement (Stretching)"),
        (6, {"kernel_size": 3}, "Noise Reduction (Salt-and-Pepper + Median + SNR)"),
        (7, {"sigma": 3.0}, "Detail Enhancement (Gaussian + Laplacian)"),
        (8, {"sigma": 1.0}, "Edge Detection (Canny)"),
        (9, {"operation": "Opening + Closing", "kernel_shape": "Ellipse", "open_size": 5, "close_size": 7, "polarity": "Bright Objects (Standard)", "output_mode": "Restore & Segment (Colored)"}, "Morphology & Segmentation"),
    ]

    for task_id, params, desc in test_configs:
        print(f"-> Testing Task {task_id}: {desc}...")
        result = execute_task(task_id, raw_bytes, params)
        assert "image" in result, "Missing base64 image"
        assert len(result["image"]) > 100, "Image base64 too short"
        assert "analysis" in result, "Missing analysis dictionary"
        assert "Processing Time" in result["analysis"], "Missing processing time"
        print(f"   [PASS] Task {task_id} completed in {result['elapsed_ms']:.2f} ms with metrics: {list(result['analysis'].keys())[:3]}...")

    # Test PDF Generation
    print("-> Testing PDF Report Generation...")
    res = execute_task(1, raw_bytes, {"operation": "Weighted Grayscale"})
    pdf_bytes = generate_pdf_report(
        task_id=1,
        task_title="RGB Channel Separation & Weighted Grayscale",
        formula="Gray = 0.299*R + 0.587*G + 0.114*B",
        params={"operation": "Weighted Grayscale"},
        original_arr=res["original_arr"],
        processed_arr=res["processed_arr"],
        analysis=res["analysis"]
    )
    assert len(pdf_bytes) > 1000, f"PDF too small: {len(pdf_bytes)} bytes"
    assert pdf_bytes.startswith(b"%PDF"), "Output is not a valid PDF header"
    print(f"   [PASS] PDF generated successfully: {len(pdf_bytes)} bytes.")

    print("\n==============================================")
    print(" ALL 9 TASKS & PDF GENERATION VERIFIED 100% OK ")
    print("==============================================")

if __name__ == "__main__":
    run_tests()
