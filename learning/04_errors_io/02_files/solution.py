# File I/O with context managers (the `with` statement closes files for you).
# reading & writing files -> https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
# pathlib (modern paths)  -> https://docs.python.org/3/library/pathlib.html
# pytest tmp_path fixture -> https://docs.pytest.org/en/stable/how-to/tmp_path.html

def write_lines(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")

def count_nonblank(path):
    with open(path, encoding="utf-8") as f:
        return sum(1 for line in f if line.strip())
