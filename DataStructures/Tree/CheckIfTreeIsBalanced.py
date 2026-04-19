class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def check_balance(root):
    if root is None:
        return 0

    left_height = check_balance(root.left)
    if left_height == -1:
        return -1
    right_height = check_balance(root.right)
    if right_height == -1:
        return -1

    if abs(left_height - right_height) > 1:
        return -1

    return max(left_height, right_height) + 1

def isBalanced(root):
    return check_balance(root) != -1

# Create Nodes
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)

print("Is the given binary tree balanced?:", isBalanced(root))
