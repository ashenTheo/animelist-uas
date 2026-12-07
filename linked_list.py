# LINKED LIST untuk Watch History
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        baru = Node(data)
        if self.head is None:
            self.head = baru
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = baru

    def traverse(self):
        hasil = []
        current = self.head
        while current:
            hasil.append(current.data)
            current = current.next
        return hasil

    def search(self, kata):
        return [d for d in self.traverse() if kata.lower() in d[1].lower()]

    def delete(self, posisi):  # posisi mulai dari 0
        previous = None
        current = self.head
        while current and posisi > 0:
            previous = current
            current = current.next
            posisi -= 1
        if current is None or posisi < 0:
            return False
        if previous is None:
            self.head = current.next
        else:
            previous.next = current.next
        return True
