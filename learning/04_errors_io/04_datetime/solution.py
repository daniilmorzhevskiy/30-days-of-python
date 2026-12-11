# datetime module: date/time arithmetic and formatting.
# datetime -> https://docs.python.org/3/library/datetime.html
# strftime/strptime format codes ->
#   https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes
from datetime import datetime

def days_between(a, b):
    return abs((b - a).days)

def reformat(s):
    return datetime.strptime(s, "%Y-%m-%d").strftime("%d/%m/%Y")
