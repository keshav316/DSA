class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
one = Node(1)
two = Node(2)
three = Node(3)
four = Node(4)
five = Node(5)
six = Node(6)
seven = Node(7)

one.left = two
one.right = three
two.left = four
two.right = five
three.left = six
three.right = seven

def bfs_traversal(root):
    queue = []
    queue.append(root)
    while queue:
        node = queue.pop(0)
        print(node.data, end=" ")
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

bfs_traversal(one)