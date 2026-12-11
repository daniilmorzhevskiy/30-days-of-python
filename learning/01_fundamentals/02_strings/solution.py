# str methods & splitting.
# str.split() with no args splits on ANY whitespace and drops empties:
#   https://docs.python.org/3/library/stdtypes.html#str.split
# Text processing overview:
#   https://realpython.com/python-strings/

def word_count(text):
    return len(text.split())
