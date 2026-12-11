# Lists vs sets; why a plain set() loses order.
# dict preserves insertion order since 3.7 (language guarantee):
#   https://docs.python.org/3/library/stdtypes.html#dict
# dict.fromkeys trick for ordered dedupe:
#   https://realpython.com/python-ordered-dict/

def dedupe(items):
    return list(dict.fromkeys(items))
