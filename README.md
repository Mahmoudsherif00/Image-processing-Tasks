# Pixel Lab — Image Processing & Learning Studio

A premium educational and interactive image-processing web application built on top of nine university image-processing modules. Every algorithm is preserved **strictly as originally implemented** in Python; the Vue 3 application provides an Apple-inspired presentation and laboratory studio layer over that processing core.

> **Light Theme** for the learning experience (Landing, Lessons, Explore, Technologies, About) · **Dark Theme** for the Image Processing Studio · **Facebook-Style Skeleton Loading** · Real measured result analysis · Downloadable **PDF Processing Reports**.

---

## Architecture

- **Frontend:** Vue 3, Vite, Vue Router 4, CSS Design Tokens
- **Backend:** Python 3.13+, FastAPI, Uvicorn, REST API
- **Processing Engine:** NumPy, OpenCV, scikit-image, Pillow, Matplotlib (100% genuine Python algorithms, never rewritten in JS)

---

## Quick Start

### 1. Install Dependencies

```bash
# Python backend
pip install -r requirements.txt

# Vue frontend
cd frontend
npm install
npm run build
cd ..
```

### 2. Run the Application

You can launch the complete app (FastAPI backend + Vue frontend) with a single command:

```bash
python run_server.py
```

Then open your browser at:
- **Web App:** [http://localhost:8000](http://localhost:8000)
- **API Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)

*(For frontend development with Vite HMR, you can also run `npm run dev` inside `frontend/` on port 5173).*

---

## The Nine Processing Tasks

| # | Task | Mathematical Formulation | Supported Operations |
|---|------|--------------------------|----------------------|
| **01** | **Color Processing** | $Y = 0.299R + 0.587G + 0.114B$ | Weighted Grayscale, OpenCV `cv2.split` (R/G/B Channels) |
| **02** | **Arithmetic Operations** | $I_{out} = \text{clip}(I_{in} \circ v, 0, 255)$ | Addition (+80), Subtraction (−50), Multiplication (×1.5), Division (÷2) |
| **03** | **Solarization** | $I_{out} = 255 \text{ if } I < T \text{ else } I$ | Configurable threshold slider (default 128) |
| **04** | **Channel Elimination** | $I_c = 0, \quad c \in \{R, G, B\}$ | Eliminate Red, Green, or Blue channel |
| **05** | **Histogram Enhancement** | $I_{out} = \frac{I - I_{min}}{I_{max} - I_{min}} \times 255$ | Linear dynamic range histogram stretching |
| **06** | **Noise Reduction** | $\text{SNR}_{dB} = 10 \log_{10}(P_{signal} / P_{noise})$ | Salt & pepper noise (5%/5%), square median filter, SNR from scratch |
| **07** | **Detail Enhancement** | $I_{sharp} = I_{blur} - \nabla^2 I_{blur}$ | Gaussian smoothing ($\sigma=3.0$) + Laplacian sharpening |
| **08** | **Edge Detection** | $E = \text{Canny}(I, \sigma)$ | Canny edge detector ($\sigma=1.0$) |
| **09** | **Morphology & Segmentation** | $I_{seg} = \text{Otsu}((I \circ K_{open}) \bullet K_{close})$ | Opening, Closing, Erosion, Dilation + Otsu & Connected Components |

---

## Studio Capabilities

1. **Upload Screen:** Drag-and-drop or file browser supporting PNG, JPG, BMP, TIFF.
2. **Workspace:** Side-by-side comparison of original and processed images.
3. **Dedicated Settings Panel:** Authentic parameters directly supported by Python functions.
4. **Independent Processing:** Every task operates strictly on the original uploaded image.
5. **Facebook-Style Skeleton Loading:** Shimmer placeholders appear only during real processing.
6. **Result Analysis:** Real calculated statistics (dimensions, dynamic range, brightness delta, SNR, pixel counts, and execution time in milliseconds).
7. **Export Options:**
   - Download Original Image (PNG)
   - Download Processed Image (PNG)
   - Generate Branded PDF Processing Report (Matplotlib `PdfPages`)
"# Image-processing-Tasks" 
