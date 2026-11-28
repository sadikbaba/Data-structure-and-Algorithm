from tree import pre_order, in_order, post_order, level_order  # noqa: I001
from bst_tree import bst_search, bst_insert, bst_delete
from node import Node

if __name__ == "__main__":
    root = Node(10)
    root.left = Node(5)
    root.right = Node(15)
    root.left.left = Node(2)
    root.left.right = Node(7)
    root.right.left = Node(12)

    print("Pre order:", pre_order(root))
    print("In order:", in_order(root))
    print("Post order:", post_order(root))
    print("level order", level_order(root))

    print("\n=== Edge cases None root ===")
    empty_root = None
    print("Edge case pre order:", pre_order(empty_root))
    print("Edge case in order:", in_order(empty_root))
    print("Edge case Post order:", post_order(empty_root))
    print("level order", level_order(empty_root))

    print("\n=== Edge cases 1 root only ===")
    single_root = Node(42)
    print("Edge case pre order:", pre_order(single_root))
    print("Edge case in order:", in_order(single_root))
    print("Edge case Post order:", post_order(single_root))
    print("level order", level_order(single_root))


    print("\n=== Bst search ===" )
    print(bst_search(root, 7))
    print(bst_search(root, 12))
    print(bst_search(root, 20))
    print(bst_search(None, 10))

    print("\n=== bst insert ===")
    root = bst_insert(None, 10)

    root = bst_insert(root, 5)
    root = bst_insert(root, 15)
    root = bst_insert(root, 2)
    root = bst_insert(root, 7)
    root = bst_insert(root, 12)

    # Duplicate test
    root = bst_insert(root, 7)

    print(in_order(root))
    print(level_order(root))

    def build_bst():
        root = None
        for value in [10, 5, 15, 2, 7, 12]:
            root = bst_insert(root, value)
        return root


    # 1. Delete a leaf node (2)
    print("\n=== Delete leaf node ===")
    root = build_bst()
    root = bst_delete(root, 2)
    print(in_order(root))


    # 2. Delete a node with one child (5)
    print("\n=== Delete node with one child ===")
    root = None
    for value in [10, 5, 15, 2]:
        root = bst_insert(root, value)

    root = bst_delete(root, 5)
    print(in_order(root))


    # 3. Delete a node with two children (5)
    print("\n=== Delete node with two children ===")
    root = build_bst()
    root = bst_delete(root, 5)
    print(in_order(root))


    # 4. Delete the root (10)
    print("\n=== Delete root ===")
    root = build_bst()
    root = bst_delete(root, 10)
    print(in_order(root))


    # 5. Delete a value that doesn't exist (99)
    print("\n=== Delete missing value ===")
    root = build_bst()
    root = bst_delete(root, 99)
    print(in_order(root))

    print("\n un balance tree")
    root = None
    for x in [10, 20, 30, 40, 50]:
        root = bst_insert(root, x)
    print(in_order(root))
    print(level_order(root))

    print("\n  balance tree")
    root = None
    for x in [30, 20, 40, 10, 50]:
        root = bst_insert(root, x)
    print(in_order(root))
    print(level_order(root))