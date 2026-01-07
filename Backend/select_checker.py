from pathlib import Path
from load_checker import load_checker
from default_check import default_check

'''
    Temporary checker selection for testing
'''

def select_checker(checkers_dir: Path):
    answer = str(input("Folosesti custom checker? [y/N]: ").strip()).lower()

    if answer == "n":
        return default_check
    
    checker_name = str(input("Introdu nume checker (ex: checker.py): ").strip())

    checker_path = checkers_dir / checker_name
    if not checker_path.exists():
        raise FileNotFoundError(f"Checker not found: {checker_path}")
    
    return load_checker(checker_path)
