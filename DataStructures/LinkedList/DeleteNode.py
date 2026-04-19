class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self,data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # delete a node
    def delete_a_node(self, key):
        current = self.head

        if current and current.data == key:
            self.head = current.next
            current = None
            return
        previous = None

        while current and current.data != key:
            previous = current
            current = current.next

        if current is None:
            return

        previous.next = current.next
        current = None

    def display(self):
        current = self.head
        while current:
            print(current.data, end = ' -> ')
            current = current.next
        print("None")

ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.append(4)
ll.append(5)
print("Before deleting: ")
ll.display()
ll.delete_a_node(4)
print("After deleting: ")
ll.display()


