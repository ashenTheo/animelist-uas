# QUEUE (FIFO) untuk Watch Later
class QueueNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self, items=()):
        self.head = None
        self.tail = None
        for item in items:
            self.enqueue(item)

    def enqueue(self, item):
        node = QueueNode(item)
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        item = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return item

    def front(self):
        if self.is_empty():
            raise IndexError("front from empty queue")
        return self.head.data

    def is_empty(self):
        return self.head is None

    def remove(self, item):
        previous = None
        current = self.head
        while current is not None:
            if current.data == item:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                return True
            previous = current
            current = current.next
        return False

    def clear(self):
        self.head = None
        self.tail = None

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current.data
            current = current.next
