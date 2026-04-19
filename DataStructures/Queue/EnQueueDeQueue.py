class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, data):
        self.queue.append(data)

    def is_empty(self):
        return len(self.queue) == 0

    def dequeue(self):
        if not self.is_empty():
            return self.queue.pop(0)
        return ("Queue is empty")

    def peek(self):
        if not self.is_empty():
            return self.queue[0]
        return ("Queue is empty")
    
    def display(self):
        print(self.queue)

q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print("Queue after enqueue:")
q.display()

print("Front element:", q.peek())

print("Dequeued element:", q.dequeue())

print("Queue after dequeue:")
q.display()