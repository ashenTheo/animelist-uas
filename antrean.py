# QUEUE (FIFO) untuk Watch Later
# Nama file bukan queue.py supaya tidak bentrok dengan modul bawaan Python
from collections import deque

class Queue:
    def __init__(self, items=()):
        self.items = deque(items)

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        return self.items.popleft()

    def front(self):
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def remove(self, item):
        if item in self.items:
            self.items.remove(item)
