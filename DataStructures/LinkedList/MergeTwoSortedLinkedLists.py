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

    def display(self):
        current = self.head
        while current:
            print(current.data, end = " -> ")
            current = current.next
        print("None")

def mergeTwoSortedLL(head1, head2):
    dummy = Node(0)
    tail = dummy

    while head1 and head2:
        if head1.data < head2.data:
            tail.next = head1
            head1 = head1.next
        else:
            tail.next = head2
            head2 = head2.next

        tail = tail.next

    if head1:
        tail.next = head1
    if head2:
        tail.next = head2

    return dummy.next

ll1 = LinkedList()
ll1.append(1)
ll1.append(3)
ll1.append(5)
print("Linked List 1: ")
ll1.display()

ll2 = LinkedList()
ll2.append(2)
ll2.append(4)
ll2.append(6)
print("Linked List 2: ")
ll2.display()

print("Merged Linked List: ")
merged_head = mergeTwoSortedLL(ll1.head, ll2.head)
current = merged_head
while current:
    print(current.data, end = " -> ")
    current = current.next
print("None")


