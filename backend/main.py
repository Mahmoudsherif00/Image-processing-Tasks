import os
import uuid
import json
from typing import Optional
from fastapi import FastAPI, UploadFile, File, Form, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles

from backend.processing import execute_task, decode_image_bytes, encode_image_to_base64_png
from backend.reports import generate_pdf_report

app = FastAPI(title="Pixel Lab API", description="FastAPI Image Processing Core for Pixel Lab")

# Enable CORS for local dev and preview
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for active sessions / recent processing results
# Map of result_id -> { task_id, original_bytes, processed_arr, original_arr, analysis, params, formula, title }
RESULTS_CACHE = {}

TASK_METADATA = {
    1: {"title": "RGB Channel Separation & Weighted Grayscale", "formula": "Gray = 0.299*R + 0.587*G + 0.114*B"},
    2: {"title": "Arithmetic Operations", "formula": "Output = clip(Pixel o Value, 0, 255)"},
    3: {"title": "Solarization", "formula": "Output = 255 if Pixel < Threshold else Pixel"},
    4: {"title": "Channel Elimination", "formula": "Channel[selected] = 0"},
    5: {"title": "Histogram Enhancement", "formula": "Output = (Pixel - min) * 255 / (max - min)"},
    6: {"title": "Noise Reduction (Median + SNR)", "formula": "SNR = 10 * log10(Signal_Power / Noise_Power)"},
    7: {"title": "Detail Enhancement (Gaussian + Laplacian)", "formula": "Sharpened = Blurred - Laplacian(Blurred)"},
    8: {"title": "Canny Edge Detection", "formula": "Edges = Canny(Image, sigma)"},
    9: {"title": "Morphology Restoration & Segmentation", "formula": "Restored = Close(Open(I, K_open), K_close) -> Otsu"},
}

@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "app": "Pixel Lab",
        "version": "2.0.0",
        "processing_engine": "Python (NumPy, OpenCV, scikit-image, Pillow, Matplotlib)"
    }

@app.post("/api/upload")
async def upload_image(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File uploaded is not a valid image.")

    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Empty file provided.")

    try:
        pil_img, np_rgb, _, _ = decode_image_bytes(content)
        h, w = np_rgb.shape[:2]
        return {
            "filename": file.filename,
            "width": w,
            "height": h,
            "dimensions": f"{w} × {h}",
            "channels": np_rgb.shape[2] if np_rgb.ndim == 3 else 1,
            "size_bytes": len(content)
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Image decoding failed: {str(e)}")

@app.post("/api/process/{task_id}")
async def process_task(
    task_id: int,
    file: UploadFile = File(...),
    params: Optional[str] = Form(None)
):
    if task_id not in TASK_METADATA:
        raise HTTPException(status_code=404, detail=f"Task {task_id} not found. Must be between 1 and 9.")

    file_bytes = await file.read()
    if not file_bytes:
        raise HTTPException(status_code=400, detail="No image bytes provided.")

    parsed_params = {}
    if params:
        try:
            parsed_params = json.loads(params)
        except Exception:
            parsed_params = {}

    try:
        result = execute_task(task_id, file_bytes, parsed_params)
        result_id = str(uuid.uuid4())

        meta = TASK_METADATA.get(task_id, {})
        RESULTS_CACHE[result_id] = {
            "task_id": task_id,
            "title": meta.get("title", f"Task {task_id}"),
            "formula": meta.get("formula", ""),
            "params": parsed_params,
            "original_arr": result["original_arr"],
            "processed_arr": result["processed_arr"],
            "analysis": result["analysis"],
            "image": result["image"],
            "intermediate_images": result.get("intermediate_images", {}),
            "histogram": result.get("histogram")
        }

        return {
            "result_id": result_id,
            "task_id": task_id,
            "image": result["image"],
            "analysis": result["analysis"],
            "elapsed_ms": result["elapsed_ms"],
            "intermediate_images": result.get("intermediate_images", {}),
            "histogram": result.get("histogram")
        }
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

@app.get("/api/results/{result_id}")
async def get_result(result_id: str):
    if result_id not in RESULTS_CACHE:
        raise HTTPException(status_code=404, detail="Result ID not found or expired.")

    res = RESULTS_CACHE[result_id]
    return {
        "result_id": result_id,
        "task_id": res["task_id"],
        "analysis": res["analysis"],
        "image": res["image"]
    }

@app.post("/api/reports/pdf")
async def export_pdf(result_id: str = Form(...)):
    if result_id not in RESULTS_CACHE:
        raise HTTPException(status_code=404, detail="Result not found to generate PDF report.")

    item = RESULTS_CACHE[result_id]
    try:
        pdf_bytes = generate_pdf_report(
            task_id=item["task_id"],
            task_title=item["title"],
            formula=item["formula"],
            params=item["params"],
            original_arr=item["original_arr"],
            processed_arr=item["processed_arr"],
            analysis=item["analysis"]
        )
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename=pixel_lab_task_{item['task_id']:02d}_report.pdf"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")

# Mount frontend/dist if built (for unified single-port serving)
frontend_dist = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")
if os.path.exists(frontend_dist):
    app.mount("/", StaticFiles(directory=frontend_dist, html=True), name="frontend")
