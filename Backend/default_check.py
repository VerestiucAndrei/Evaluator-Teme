from normalize_output import normalize_output

'''
    This is the default check that compares program output and test output.
    It just does string comparison and is the default option for when a
    custom checker isnt present.
'''

def default_check(program_output: str, input_data: str, expected_output: str) -> str:
    # Compares program output to expected output

    actual_output = normalize_output(program_output)
    expected_output = normalize_output(expected_output)

    if actual_output == expected_output:
        return "Accepted"
    else:
        return "Wrong Answer"