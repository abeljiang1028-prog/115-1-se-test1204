import sys
from pathlib import Path

# Preserve the existing app package layout used for local Uvicorn runs.
sys.path.insert(0, str(Path(__file__).resolve().parent / "backend"))

from app.main import app
