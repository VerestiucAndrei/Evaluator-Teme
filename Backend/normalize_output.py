def normalize_output(source_output: str) -> str:
    # Normalize output: removes empty spaces, splits the lines into a list, removes empty lines at the end
    
    lines = source_output.splitlines()
    for line in lines:
        line = line.rstrip()  # Removes empty spaces at the end of each line
    
    while lines and lines[-1] == "":
        lines.pop()

    return "\n".join(lines) 