from pathlib import Path

# Reads the text from a file and returns a string
def read_text_from_file(path: Path) -> str:
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"File does not exist: {path}")
    
    return path.read_text()
