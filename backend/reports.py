import os
import tempfile
os.environ.setdefault("MPLCONFIGDIR", os.path.join(tempfile.gettempdir(), "pixel_lab_matplotlib"))

import io
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np
from PIL import Image

def generate_pdf_report(
    task_id: int,
    task_title: str,
    formula: str,
    params: dict,
    original_arr: np.ndarray,
    processed_arr: np.ndarray,
    analysis: dict,
) -> bytes:
    """
    Generates a high-quality PDF Processing Report using Matplotlib PdfPages.
    Contains Pixel Lab branding, formulas, side-by-side images, applied parameters,
    and all measured analysis statistics.
    """
    pdf_buffer = io.BytesIO()

    with PdfPages(pdf_buffer) as pdf:
        # Create figure with 8.5 x 11 inch (letter/A4 ratio), 300 DPI layout
        fig = plt.figure(figsize=(8.5, 11), dpi=150)
        fig.patch.set_facecolor('#FFFFFF')

        # Header / Branding banner
        # Title & subtitle
        plt.figtext(0.08, 0.94, "PIXEL LAB", fontsize=20, fontweight='bold', color='#101827', family='sans-serif')
        plt.figtext(0.08, 0.915, "IMAGE PROCESSING & LEARNING STUDIO — PROCESSING REPORT", fontsize=9, fontweight='semibold', color='#38BDF8', family='sans-serif')
        plt.figtext(0.92, 0.94, f"TASK {task_id:02d}", fontsize=16, fontweight='bold', color='#475569', ha='right', family='sans-serif')

        # Horizontal divider
        fig.lines.extend([
            plt.Line2D([0.08, 0.92], [0.90, 0.90], transform=fig.transFigure, color='#E2E8F0', linewidth=1.5)
        ])

        # Task title & summary section
        plt.figtext(0.08, 0.865, task_title, fontsize=15, fontweight='bold', color='#101827', family='sans-serif')
        plt.figtext(0.08, 0.835, f"Formula:  {formula}", fontsize=11, fontweight='medium', color='#38BDF8', family='monospace')

        # Side-by-side Images
        # Left: Original
        ax_orig = fig.add_axes([0.08, 0.50, 0.40, 0.30])
        if original_arr.ndim == 2:
            ax_orig.imshow(original_arr, cmap='gray')
        else:
            ax_orig.imshow(original_arr)
        ax_orig.set_title("Original Source Image", fontsize=11, fontweight='bold', color='#101827', pad=8)
        ax_orig.axis('off')

        # Right: Processed
        ax_proc = fig.add_axes([0.52, 0.50, 0.40, 0.30])
        if processed_arr.dtype == bool:
            ax_proc.imshow(processed_arr, cmap='gray')
        elif processed_arr.ndim == 2:
            ax_proc.imshow(processed_arr, cmap='gray')
        elif processed_arr.ndim == 3 and processed_arr.shape[2] == 3:
            ax_proc.imshow(processed_arr)
        else:
            ax_proc.imshow(processed_arr)
        ax_proc.set_title("Processed Output Image", fontsize=11, fontweight='bold', color='#101827', pad=8)
        ax_proc.axis('off')

        # Divider between images and data
        fig.lines.extend([
            plt.Line2D([0.08, 0.92], [0.47, 0.47], transform=fig.transFigure, color='#E2E8F0', linewidth=1)
        ])

        # Analysis & Metrics Section
        plt.figtext(0.08, 0.435, "Measured Analysis & Calculations", fontsize=13, fontweight='bold', color='#101827')

        # Draw clean table-like list of key-value pairs
        items = list(analysis.items())
        y_pos = 0.40
        for i, (k, v) in enumerate(items):
            x_label = 0.08 if (i % 2 == 0) else 0.52
            x_val = 0.28 if (i % 2 == 0) else 0.72
            current_y = y_pos - (i // 2) * 0.035

            if current_y < 0.12:
                break

            plt.figtext(x_label, current_y, f"{k}:", fontsize=9, fontweight='semibold', color='#64748B', family='sans-serif')
            plt.figtext(x_val, current_y, str(v), fontsize=9, fontweight='bold', color='#101827', family='sans-serif')

        # Applied Parameters box
        if params:
            param_str = ", ".join([f"{k} = {v}" for k, v in params.items()])
        else:
            param_str = "None (Standard Assignment Defaults)"
        plt.figtext(0.08, 0.15, "Applied Parameters:", fontsize=10, fontweight='bold', color='#101827')
        plt.figtext(0.26, 0.15, param_str, fontsize=10, fontweight='medium', color='#38BDF8', family='monospace')

        # Footer
        fig.lines.extend([
            plt.Line2D([0.08, 0.92], [0.08, 0.08], transform=fig.transFigure, color='#E2E8F0', linewidth=1)
        ])
        plt.figtext(0.08, 0.05, "Pixel Lab — Verified Image Processing Core (NumPy, OpenCV, scikit-image)", fontsize=8, color='#94A3B8')
        plt.figtext(0.92, 0.05, "Confidential Educational Report", fontsize=8, color='#94A3B8', ha='right')

        pdf.savefig(fig)
        plt.close(fig)

    pdf_buffer.seek(0)
    return pdf_buffer.getvalue()
