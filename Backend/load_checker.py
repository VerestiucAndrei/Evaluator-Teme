import importlib.util
from pathlib import Path

'''
    Creates a module from checker.py (or whatever the custom checker's name is)
    Calls check() from said module to see if program output is correct
'''

def load_checker(checker_path: Path):
    spec = importlib.util.spec_from_file_location(
        "custom_checker",
        checker_path
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    if not hasattr(module, "check"):
        raise RuntimeError("Checker must define a check() function")
    
    return module.check
