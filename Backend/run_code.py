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
            "success": False,
            "error": "Source file doesn't exist",
            "stdout": "",
            "stderr": "",
            "cmd": None,
            "returncode": None
        }
    
    # Check if g++ compiler is available
    if shutil.which("g++") is None:
        return {
            "success": False,
            "error": "g++ not found",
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

    
    try:
        # Run the compiler
        result = subprocess.run(
            cmd,
            capture_output = True,
            text = True
        )

        is_successful = (result.returncode == 0)
        if is_successful:
            return_error = None
        else:
            return_error = "Compilation failed"
        
        return {
            "success": (result.returncode == 0),
            "error": return_error,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "cmd": cmd,
            "returncode": result.returncode
        }
    
    except Exception:
        # Compiler failed due to something unexpected
        return {
            "success": False,
            "error": f"Compile error: {Exception}",
            "stdout": "",
            "stderr": "",
            "cmd": cmd,
            "returncode": None
        }
    

'''
    Dict ul va fi de forma
    {
        "status": 
        "exit_code":
        "time":
        "stdout":
        "stderr":
    }
'''
import time

def run_on_test(executable_path: Path, input_path: Path, timeout_in_seconds: float = 2.0) -> dict:

    executable_path = Path(executable_path)
    input_path = Path(input_path)

    # Check if files exist
    if not executable_path.exists():
        return {
            "status": "Executable file doesn't exist",
            "exit_code": None,
            "time": 0.0,
            "stdout": None,
            "stderr": None
        }
    
    if not input_path.exists():
        return {
            "status": "Input file doesn't exist",
            "exit_code": None,
            "time": 0.0,
            "stdout": None,
            "stderr": None
        }
    
    cmd = [str(executable_path)]

    # Open input file and run program
    with open(input_path,"r") as fin:
        time_of_program_start = time.perf_counter()
        
        try:
            result = subprocess.run(
                cmd,
                stdin = fin,
                capture_output = True,
                text = True,
                timeout = timeout_in_seconds
            )
            time_elapsed = time.perf_counter() - time_of_program_start

            if result.returncode == 0:
                status = "OK"
            else:
                status = "Runtime error"

            return {
                "status": status,
                "exit_code": result.returncode,
                "time": time_elapsed,
                "stdout": result.stdout,
                "stderr":result.stderr
            }
        
        except subprocess.TimeoutExpired as time_limit:
            time_elapsed = time.perf_counter() - time_of_program_start
            # Program exceeded time limit

            return {
                "status": "Time limit exceeded",
                "exit_code": None,
                "time": time_elapsed,
                "stdout": time_limit.stdout,
                "stderr": time_limit.stderr
            }