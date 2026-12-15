from manager import QueueClient


class Minion(QueueClient):
    def __init__(self):
        super().__init__()

    def execute(self):
        while True:
            task = self.task_queue.get()
            task.work()
            self.result_queue.put(task)


if __name__ == "__main__":
    minion = Minion()
    minion.execute()

