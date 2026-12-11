# dicts as counters; the idiomatic tool is collections.Counter.
# Counter -> https://docs.python.org/3/library/collections.html#collections.Counter
# dict.get / setdefault -> https://docs.python.org/3/library/stdtypes.html#dict.get
from collections import Counter

def char_frequency(text):
    return dict(Counter(text))
