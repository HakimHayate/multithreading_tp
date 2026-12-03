import numpy as np

from manager import QueueClient
from task import Task


class Boss(QueueClient):
    def __init__(self):
        super().__init__()
        self.tasks = [Task(identifier=i) for i in range(10)]

    def execute(self):
        for task in self.tasks:
            self.task_queue.put(task)

        for _ in range(len(self.tasks)):
            task = self.result_queue.get()
            np.testing.assert_allclose(task.a @ task.x, task.b)
            print(f"Task {task.identifier}: OK ({task.time:.4f} s)")


if __name__ == "__main__":
    boss = Boss()
    boss.execute()
