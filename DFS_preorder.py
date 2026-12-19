class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

one = Node(1)
two = Node(2)
three = Node(3)
four = Node(4)
five = Node(5)
six = Node(6)
seven = Node(7)
eight = Node(8)
nine = Node(9)
ten = Node(10)

three.left = two
three.right = nine
eight.left = one
eight.right = six
four.left = eight 
four.right = ten
five.left = three
five.right = four

def preorder_traversal(root): # root | left | right
    if root is None:
        return
    print(root.val, end=" ")
    preorder_traversal(root.left)
    preorder_traversal(root.right)
print("Preorder Traversal: ", end="")
preorder_traversal(five)

def inorder_traversal(root): # left | root | right
    if root is None:
        return 
    inorder_traversal(root.left)
    print(root.val, end=" ")
    inorder_traversal(root.right)
print("\nInorder Traversal: ", end="")
inorder_traversal(five)

def postorder_traversal(root): # left | right | root
    if root is None:
        return 
    postorder_traversal(root.left)
    postorder_traversal(root.right)
    print(root.val, end=" ")
print("\nPostorder Traversal: ", end="")
postorder_traversal(five)