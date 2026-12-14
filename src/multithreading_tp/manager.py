from multiprocessing import Queue
from multiprocessing.managers import BaseManager


class QueueManager(BaseManager):
    def __init__(self):
        super().__init__(address=("localhost", 8000), authkey=b"abc")
        self.task_queue = Queue(10)
        self.result_queue = Queue(10)

    def get_task_queue(self):
        return self.task_queue

    def get_result_queue(self):
        return self.result_queue


class QueueClient:
    def __init__(self):
        manager = BaseManager(address=("localhost", 8000), authkey=b"abc")
        manager.connect()
        
        BaseManager.register("get_task_queue")
        BaseManager.register("get_result_queue")


        self.task_queue = manager.get_task_queue()
        self.result_queue = manager.get_result_queue()

    def get_task_queue(self):
        return self.task_queue

    def get_result_queue(self):
        return self.result_queue


if __name__ == "__main__":
    manager = QueueManager()

    QueueManager.register("get_task_queue", callable=manager.get_task_queue)
    QueueManager.register("get_result_queue", callable=manager.get_result_queue)

    manager.get_server().serve_forever()
