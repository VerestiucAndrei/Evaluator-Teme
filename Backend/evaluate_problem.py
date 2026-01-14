from pathlib import Path

from run_code import compile_cpp, run_on_test
from read_text_from_file import read_text_from_file
from default_check import default_check
from load_checker import load_checker
from get_binary_path import get_binary_path


def evaluate_problem(problems, prob_id: int, source_path: str) -> list[dict]:
    results = []

    # Get problem data
    problem = problems.data.get(prob_id)
    if problem is None:
        return results

    tests_dir = Path(f"tests_data/{str(prob_id)}")

    # Select checker
    if problem.get("checker_path"):
        check_function = load_checker(Path(problem["checker_path"]))
        use_default = False
    else:
        check_function = default_check
        use_default = True

    # Compile
    binary_path = get_binary_path(source_path)
    compile_result = compile_cpp(Path(source_path),binary_path)
    if not compile_result["success"]:
        # all tests fail on compile error
        for i, _ in enumerate(sorted(tests_dir.glob("*.in")), start=1):
            results.append({
                "test": i,
                "verdict": "Wrong Answer",
                "score": 0
            })
        return results


    # Run tests
    input_files = sorted(tests_dir.glob("*.in"))

    for test_id, input_file in enumerate(input_files, start=1):

        run_result = run_on_test(binary_path, input_file)

        if run_result["status"] != "OK":
            results.append({
                "test": test_id,
                "verdict": "Wrong Answer",
                "score": 0
            })
            continue

        if use_default:
            expected_output = read_text_from_file(
                input_file.with_suffix(".out")
            )
        else:
            expected_output = ""


        input_data = read_text_from_file(input_file)
        verdict = check_function(
            run_result["stdout"],
            input_data,
            expected_output
        )

        results.append({
            "test": test_id,
            "verdict": verdict,
            "score": 1 if verdict == "Accepted" else 0
        })

    return results
