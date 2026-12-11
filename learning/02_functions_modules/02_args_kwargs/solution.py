# *args and **kwargs: arbitrary positional / keyword arguments.
# PEP on arg syntax -> https://docs.python.org/3/tutorial/controlflow.html#arbitrary-argument-lists
# Real Python guide -> https://realpython.com/python-kwargs-and-args/
# str.join / f-strings -> https://docs.python.org/3/library/stdtypes.html#str.join

def make_tag(name, *children, **attrs):
    attr_str = ""
    for key, value in attrs.items():
        key = key[:-1] if key.endswith("_") else key
        attr_str += f' {key}="{value}"'
    inner = "".join(children)
    return f"<{name}{attr_str}>{inner}</{name}>"
