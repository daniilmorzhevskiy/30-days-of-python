# Regular expressions.
# re module -> https://docs.python.org/3/library/re.html
# re.findall -> https://docs.python.org/3/library/re.html#re.findall
# interactive tester (great for learning patterns) -> https://regex101.com/
# tutorial -> https://realpython.com/regex-python/
import re

_EMAIL = re.compile(r"[A-Za-z0-9._+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

def extract_emails(text):
    return _EMAIL.findall(text)
