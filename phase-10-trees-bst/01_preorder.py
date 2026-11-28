def preorder(node):
    if node is None:
        return []

    return [node.value] + preorder(node.left) + preorder(node.right)