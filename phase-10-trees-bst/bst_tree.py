from node import Node


def bst_search(node, target):
    current = node
    while current is not None:
        if target == current.value:
            return True
        if target < current.value:
            current = current.left
        else:
            current = current.right
    return False


def bst_insert(root, value):
    if root is None:
        return Node(value)

    current = root
    while current is not None:
        if value < current.value:
            if current.left is  None:
                current.left = Node(value)
                break
            current = current.left

        elif value > current.value:
            if current.right is None:
               current.right = Node(value)
               break
            current = current.right
        else: 
            break

    return root


def bst_delete(root, target):
    if root is None:
        return None

    parent = None
    current = root

    while current is not None and current.value != target:
        parent = current
        if target < current.value:
            current = current.left
        else:
            current = current.right

    # Target not in tree
    if current is None:
        return root

    if current.left is not None and current.right is not None:
        succ_parent = current
        successor = current.right
        while successor.left is not None:
            succ_parent = successor
            successor = successor.left

        current.value = successor.value
        parent = succ_parent
        current = successor

    
    child = current.left if current.left is not None else current.right

    if parent is None:
        return child
    if parent.left is current:
        parent.left = child
    else:
        parent.right = child

    return root