import time

import numpy as np
import json

class Task:
    def __init__(self, identifier=0, size=None):
        self.identifier = identifier
        
        self.size = size or np.random.randint(300, 3_000)
        
        self.a = np.random.rand(self.size, self.size)
        self.b = np.random.rand(self.size)
        
        self.x = np.zeros(self.size)
        self.time = 0

    def work(self):
        start = time.perf_counter()
        self.x = np.linalg.solve(self.a, self.b)
        self.time = time.perf_counter() - start

    def to_json(self) -> str :
        return json.dumps({"a" : self.a.tolist(), 
                            "x" : self.x.tolist(), 
                            "b" : self.b.tolist(),
                            'size' : self.size,
                            "identifier" : self.identifier})

    @staticmethod
    def from_json(text: str) -> "Task":
        d = json.loads(text)
        result = Task(identifier=d['identifier'], size=d['size'])
        result.a = np.asarray(d['a'])
        result.b = np.asarray(d['b'])
        result.x = np.asarray(d['x'])
        return result

    def __eq__(self, other: "Task") -> bool:
        return other.size == self.size and self.identifier == other.identifier and np.allclose(other.a, self.a) and np.allclose(other.b, self.b) and np.allclose(other.x, self.x)