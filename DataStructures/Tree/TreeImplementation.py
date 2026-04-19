class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# Create Nodes
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)

root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

# Display root and children
print("Root:", root.data)
print("Left Child:", root.left.data)
print("Right Child:", root.right.data)
print("Left of left Child:", root.left.left.data)
print("Right of left Child:", root.left.right.data)

