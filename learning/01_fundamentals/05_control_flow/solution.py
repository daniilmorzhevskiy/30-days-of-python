# Branching, modulo, range. The classic interview warm-up.
# control flow -> https://docs.python.org/3/tutorial/controlflow.html
# why test the combined (15) case first: ordering of conditions matters.
# Good discussion: https://blog.codinghorror.com/why-cant-programmers-program/

def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            out.append("FizzBuzz")
        elif i % 3 == 0:
            out.append("Fizz")
        elif i % 5 == 0:
            out.append("Buzz")
        else:
            out.append(str(i))
    return out
