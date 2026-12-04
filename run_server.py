"""
Pixel Lab — Application Server Runner
Runs the FastAPI backend and serves the Vue.js frontend on http://localhost:8000.
"""

import sys
import os
import uvicorn

if __name__ == "__main__":
    # Ensure project root is on PYTHONPATH
    project_root = os.path.dirname(os.path.abspath(__file__))
    if project_root not in sys.path:
        sys.path.insert(0, project_root)

    print("==================================================")
    print("  PIXEL LAB — Image Processing & Learning Studio  ")
    print("==================================================")
    print("  Server starting on: http://localhost:8000       ")
    print("  API Docs available: http://localhost:8000/docs  ")
    print("==================================================")

    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
