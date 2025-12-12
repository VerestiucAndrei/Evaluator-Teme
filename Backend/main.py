from pathlib import Path
from run_code import compile_cpp, run_on_test
import problems
import sys, os


currentDir = os.path.dirname(__file__)
print("Introdu nume fisier sursa")
source = str(input())
source_path = os.path.join(currentDir, source)
binary_path = source_path.with_suffix(".exe")

print("Introdu nume fisier input test")
input_text = str(input())
input_path = os.path.join(currentDir, input_text)
                  

info = compile_cpp(source_path, binary_path)
print(info["success"])
print(info["stderr"])

if not info["success"]:
    sys.exit(0)


result = run_on_test(binary_path, input_path, timeout_in_seconds = 2.0)
print(result["status"])
print(result["exit_code"])
print(result["time"])
print(result["stdout"])
print(result["stderr"])

    