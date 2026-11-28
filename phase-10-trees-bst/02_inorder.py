def inorder(node):
    if node is None:
        return []

    return inorder(node.left) + [node.value] + inorder(node.right)