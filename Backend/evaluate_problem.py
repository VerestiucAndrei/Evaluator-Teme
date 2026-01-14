from pathlib import Path
import os
from run_code import compile_cpp, run_on_test
from read_text_from_file import read_text_from_file
from default_check import default_check
from load_checker import load_checker
from get_binary_path import get_binary_path

def evaluate_problem(problems, prob_id: int, source_path: str) -> list[tuple]:
    """
    Returneaza o lista de tupluri: [("Test 1", "Accepted", "10.0p"), ...]
    """
    results = []

    # 1. Verificam existenta problemei
    problem = problems.data.get(prob_id)
    if problem is None:
        return []

    # FIX: Folosim calea absoluta din obiectul problems
    tests_dir = Path(problems.tests_base_dir) / str(prob_id)

    # 2. Configuram Checker-ul
    checker_path_str = problem.get("checker_script") # sau checker_path, depinde cum ai salvat in json
    check_function = default_check
    use_default = True

    if checker_path_str:
        checker_full_path = tests_dir / checker_path_str
        if checker_full_path.exists():
            try:
                check_function = load_checker(checker_full_path)
                use_default = False
            except:
                pass

    # 3. Gasim fisierele si calculam punctajul
    # Sortam natural (1, 2, ... 10)
    input_files = sorted(tests_dir.glob("*.in"), key=lambda p: int(p.stem) if p.stem.isdigit() else p.stem)
    total_tests = len(input_files)
    
    if total_tests == 0:
        return []

    points_per_test = 100.0 / total_tests

    # 4. Compilare
    binary_path = get_binary_path(source_path)
    compile_result = compile_cpp(Path(source_path), binary_path)
    
    # -- CAZ: EROARE COMPILARE --
    if not compile_result["success"]:
        for i in range(1, total_tests + 1):
            # Returnam direct tuplul formatat
            results.append((
                f"Test {i}", 
                "Compilation Error", 
                "0p"
            ))
        return results

    # 5. Rularea testelor
    for test_id, input_file in enumerate(input_files, start=1):
        
        run_result = run_on_test(binary_path, input_file)
        
        verdict = ""
        final_score = 0.0

        # -- CAZ: EROARE RULARE (Time Limit, Runtime Error) --
        if run_result["status"] not in ["OK", "Success"]:
            verdict = run_result["status"]
            final_score = 0.0
        
        else:
            # -- CAZ: RULARE OK -> VERIFICARE CHECKER --
            input_data = read_text_from_file(input_file)
            
            if use_default:
                expected_output = read_text_from_file(input_file.with_suffix(".out"))
            else:
                expected_output = "" # Custom checker nu are nevoie neaparat de expected output

            try:
                # checkerul primeste string-urile
                check_res = check_function(run_result["stdout"], input_data, expected_output)
                
                # Suport pentru checkere care returneaza (Bool, Message) sau doar String
                if isinstance(check_res, tuple):
                    is_correct = check_res[0]
                    verdict = check_res[1] # Mesajul custom
                elif check_res == "Accepted":
                    is_correct = True
                    verdict = "Accepted"
                elif check_res == "Wrong Answer":
                    is_correct = False
                    verdict = "Wrong Answer"
                else:
                    # Fallback
                    is_correct = False
                    verdict = str(check_res)

                if is_correct:
                    final_score = points_per_test
                    if verdict == "Accepted" or verdict == True:
                        verdict = "Accepted"
                else:
                    final_score = 0.0
                    if verdict == "Accepted" or verdict == True: # Safety check
                        verdict = "Wrong Answer"

            except Exception as e:
                verdict = f"Checker Error: {e}"
                final_score = 0.0

        score_str = round(final_score, 2)
        if final_score.is_integer():
             score_str = final_score

        results.append((
            f"Test {test_id}",  
            verdict,            
            score_str           
        ))
    
    # Curatenie
    if binary_path.exists():
        try: os.remove(binary_path)
        except: pass

    return results