from multithreading_tp.task import Task
import numpy as np


def test_work():
    task = Task(size=200)
    assert not np.allclose(task.a @ task.x, task.b) 

    task.work()
    np.testing.assert_allclose(task.a @ task.x, task.b)

def test_task():
    a = Task()
    txt = a.to_json()
    b = Task.from_json(txt)

    assert a == b