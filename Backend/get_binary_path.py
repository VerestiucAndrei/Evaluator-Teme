import os
from pathlib import Path

def get_binary_path(source_path: Path) -> Path:
    if os.name == "nt":  # Windows
        return source_path.with_suffix(".exe")
    else:               # macOS / Linux
        return source_path.with_suffix("")
