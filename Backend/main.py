from pathlib import Path
from run_code import compile_cpp, run_on_test
import problems
import sys, os
from read_text_from_file import read_text_from_file
from default_check import default_check
from select_checker import select_checker
from get_binary_path import get_binary_path

# Setup
currentDir = os.path.dirname(__file__)
source_location = Path("C:/Users/andre/Desktop/projects/ip/Surse si teste proiect/Surse")
test_location = Path("C:/Users/andre/Desktop/projects/ip/Surse si teste proiect/Teste")
checker_location = Path("C:/Users/andre/Desktop/projects/ip/Surse si teste proiect/Checker")

# Read file names
source = str(input("Introdu nume fisier sursa: ").strip())
source_path = source_location / source
binary_path = get_binary_path(source_path)

input_text = str(input("Introdu nume fisier input test: ").strip())
input_path = test_location / input_text


# Compile
info = compile_cpp(source_path, binary_path)
print(info["success"])
print(info["stderr"])

if not info["success"]:
    sys.exit(0)

# Run test
result = run_on_test(binary_path, input_path, timeout_in_seconds = 2.0)
print(result["status"])
print(result["exit_code"])
print(result["time"])
print(result["stdout"])
print(result["stderr"])


# Select check function
check_function = select_checker(checker_location)

# Check if test is correct
program_output = result["stdout"]
input_data = read_text_from_file(input_path)

if check_function is default_check:
    output_text = str(input("Introdu nume fisier output: ").strip())
    output_path = os.path.join(test_location, output_text)
    expected_output = read_text_from_file(output_path)
else:
    expected_output = ""

print(check_function(program_output, input_data, expected_output))