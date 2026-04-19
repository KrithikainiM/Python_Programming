class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def find_lca(root, n1, n2):
    if root is None:
        return 0

    if root.data == n1 or root.data == n2:
        return root

    left_lca = find_lca(root.left, n1, n2)
    right_lca = find_lca(root.right, n1, n2)

    if left_lca and right_lca:
        return root

    return left_lca if left_lca else right_lca


# Create Nodes
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.left = TreeNode(6)
root.right.right = TreeNode(7)

lca = find_lca(root, 4, 7)

print("Lowest Common Ancestor:", lca.data)