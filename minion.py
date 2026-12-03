import numpy as np

from manager import QueueClient
from task import Task


class Minion(QueueClient):
    def __init__(self):
        super().__init__()
        self.task = self.tasks_queue.get()

    def execute(self):
        self.task.work()
        self.result_queue.put(self.task)


if __name__ == "__main__":
    minion = Minion()
    