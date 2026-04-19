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

    def isPalindrome(self):
        slow = self.head
        fast = self.head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        previous = None
        current = slow

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        # Compare both halves
        left = self.head
        right = previous

        while right:
            if left.data != right.data:
                return False
            left = left.next
            right = right.next

        return True

    def display(self):
        current = self.head
        while current:
            print(current.data, end = " -> ")
            current = current.next
        print("None")

ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.append(2)
ll.append(1)
print("Linked List given: ")
ll.display()
if ll.isPalindrome():
    print("Palindrome")
else:
    print("Not Palindrome")
