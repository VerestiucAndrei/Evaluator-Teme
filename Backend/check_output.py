from normalize_output import normalize_output

def check_output(program_output: str, test_output: str) -> str:
    # Compares program output to expected output

    actual_output = normalize_output(program_output)
    expected_output = normalize_output(test_output)

    if actual_output == expected_output:
        return "Accepted"
    else:
        return "Wrong Answer"