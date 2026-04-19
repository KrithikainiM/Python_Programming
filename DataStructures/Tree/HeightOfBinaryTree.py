class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def find_height(root):
    if root is None:
        return 0

    left_height = find_height(root.left)
    right_height = find_height(root.right)

    return max(left_height, right_height) + 1

# Create Nodes
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)

print("Height of binary tree given: ", find_height(root))

