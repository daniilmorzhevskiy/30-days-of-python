# Pulls together: classes, dict state, invariants, ordering.
# argparse (to turn this into a real CLI) ->
#   https://docs.python.org/3/library/argparse.html
# building a CLI -> https://realpython.com/command-line-interfaces-python-argparse/

class Task:
    def __init__(self, task_id, text):
        self.id = task_id
        self.text = text
        self.done = False

class TodoList:
    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def add(self, text):
        task_id = self._next_id
        self._tasks[task_id] = Task(task_id, text)
        self._next_id += 1
        return task_id

    def complete(self, task_id):
        self._tasks[task_id].done = True   # KeyError if unknown

    def pending(self):
        return [t.text for t in self._tasks.values() if not t.done]

    def done(self):
        return [t.text for t in self._tasks.values() if t.done]
