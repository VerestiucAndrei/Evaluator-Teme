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
