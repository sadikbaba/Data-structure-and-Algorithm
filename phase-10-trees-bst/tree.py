from collections import deque


def pre_order(node):
    if node is None:
        return []

    return [node.value] + pre_order(node.left) + pre_order(node.right)


def in_order(node):
    if node is None:
        return []

    return in_order(node.left) + [node.value] + in_order(node.right)


def post_order(node):
    if node is None:
        return []

    return post_order(node.left) + post_order(node.right) + [node.value]


def level_order(node):
    if node is None:
        return []
    queue = deque([node])
    result = []

    while queue:
        current = queue.popleft()
        result.append(current.value)

        if current.left is not None:
            queue.append(current.left)
        if current.right is not None:
            queue.append(current.right)
    return result
