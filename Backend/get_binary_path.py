import os
from pathlib import Path

def get_binary_path(source_path: Path) -> Path:
    source_path = Path(source_path)
    if os.name == "nt":  # Windows
        return source_path.with_suffix(".exe")
    else:               # macOS / Linux
        return source_path.with_suffix("")
