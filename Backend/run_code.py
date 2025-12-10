import subprocess
from pathlib import Path
import shutil

'''
    Dict ul returnat va fi de forma
    {
        "success": True / False,
        "error": Descriere a erorii eg. "Eroare de compilare"
        "stdout": output (string)
        "stderr": eroare data de compilator
        "cmd": comanda cu care am chemat compilatorul
        "returncode": codul de iesire a programului
    }
'''

def compile_cpp(source_path: Path, ouput_path: Path) -> dict:
    
    source_path = Path(source_path)
    ouput_path = Path(ouput_path)

    # Check if source exists
    if not source_path.exists():
        return {
            "success": 0,
            "error": "Fisierul sursa nu exista",
            "stdout": "",
            "stderr": "",
            "cmd": None,
            "returncode": None
        }
    
    # Check if g++ compiler is available
    if shutil.which("g++") is None:
        return {
            "success": 0,
            "error": "Nu s-a gasit g++",
            "stdout": "",
            "stderr": "",
            "cmd": None,
            "returncode": None
        }
    
    # Create compile command
    cmd = [
        "g++",
        "-std=c++20",
        "-O2",
        "-Wall",
        str(source_path),
        "-o",
        str(ouput_path)
    ]