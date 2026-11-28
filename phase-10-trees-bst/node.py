from tree import pre_order, in_order, post_order , level_order # noqa: I001

class Node:
    def __init__(self, value):
        self.value = value
        self.right = None
        self.left = None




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


