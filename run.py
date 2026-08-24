"""
NEXUS-M: One-Click Application Launcher
=======================================
Starts the FastAPI web server on http://127.0.0.1:8000
"""

import sys
import os
import webbrowser
import threading
import time
from pathlib import Path

# Add project root to sys.path
PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

if sys.platform == "win32":
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
        if hasattr(sys.stderr, "reconfigure"):
            sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

import uvicorn

def open_browser():
    time.sleep(1.2)
    webbrowser.open("http://127.0.0.1:8000")

if __name__ == "__main__":
    print("=" * 65)
    print("🚀 NEXUS-M: Multimodal AI & Adaptive Decision Fusion System")
    print("📌 Final Year Capstone Project (v2.0.0)")
    print("🌐 Web Dashboard: http://127.0.0.1:8000")
    print("📖 API Documentation: http://127.0.0.1:8000/docs")
    print("=" * 65)

    # Launch browser automatically
    threading.Thread(target=open_browser, daemon=True).start()

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
