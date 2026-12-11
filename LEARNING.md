# Python: from ~zero to Strong Junior

A test-driven learning track built on top of the original *30 Days of Python*
material (kept under the `NN_Day_*` folders as reference reading).

## How it works

Every task is a flat folder with a fixed 4-file contract:

```
some_task/
  README.md        # the spec: goal, signature, examples, acceptance criteria
  task.py          # YOUR file. A stub that raises NotImplementedError.
  solution.py      # reference answer + links to docs/articles in comments
  test_<topic>.py  # pytest checks (uniquely named per folder). Imports task.py by default.
```

Workflow per task:

1. Read `README.md`.
2. Implement the function(s) in `task.py`.
3. Run the test for that task (red -> green):

   ```bash
   pytest learning/01_fundamentals/02_strings/        # or run the folder
   ```

   (Test files are named per topic, e.g. `test_strings.py` — running the folder
   finds it without needing the exact filename.)

4. Stuck? Open `solution.py` — it has the answer and curated links.

## Verifying the reference solutions

The tests import `task` by default. Set `USE_SOLUTION=1` to point every test at
`solution.py` instead — useful to confirm a task's test suite is itself correct:

```bash
USE_SOLUTION=1 pytest learning
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest                             # run the whole tree
```

## Map

| Stage | Folder | Focus |
|-------|--------|-------|
| 0 | `learning/00_setup` | venv, pip, pytest, how to run things |
| 1 | `learning/01_fundamentals` | types, strings, collections, control flow |
| 2 | `learning/02_functions_modules` | functions, args, scope, higher-order |
| 3 | `learning/03_oop` | classes, inheritance, dunder, dataclasses |
| 4 | `learning/04_errors_io` | exceptions, files, regex, datetime |
| 5 | `learning/05_pythonic` | comprehensions, iterators/generators, decorators |
| 6 | `learning/06_mini_projects` | multi-file apps tying it together |
| A | `advanced/pytest` | fixtures, parametrize, mocking, markers |
| A | `advanced/api` | build your own API: Flask, then FastAPI |
| A | `advanced/playwright` | browser automation / E2E |
| A | `advanced/selenium` | browser automation (classic) |
| A | `postman_js` | JS test scripts for Postman (pm.test / pm.expect) |

The ordering mirrors the Strong Junior bar: fluent core Python + OOP, you can
write and test your own code, you know one web framework and basic HTTP/API work.


---

## Заключение (оригинальный Day 30)

- [Day 30](#day-30)
  - [Conclusions](#conclusions)
  - [Testimony](#testimony)

# Day 30


## Conclusions

In the process of preparing this material I  have learned quite a lot and you have inspired me to do more. Congratulations for making it to this level. If you have done all the exercise and the projects, now you are capable to go to  a data analysis, data science, machine learning or web development paths. [Support the author for more educational materials](https://www.paypal.com/paypalme/asabeneh).

## Testimony
Now it is time to express your thoughts about the Author and 30DaysOfPython. You can leave your testimonial on this [link](https://www.asabeneh.com/testimonials)

GIVE FEEDBACK:
http://thirtydayofpython-api.herokuapp.com/feedback

🎉 CONGRATULATIONS ! 🎉
