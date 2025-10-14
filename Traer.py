def preorder(r):
    if r is None:
        return
    
    stack = []
    visited = []
    stack.append(r)

    while len(stack) > 0:
        v = stack.pop()
        visited.append(v)
        if v.left is not None:
            stack.append(v.left)
        if v.right is not None:
            stack.append(v.right)
    

def postorder(r):
    if r is None:
        return
    
    stack = [] #first-in-first-out
    visited = [] #first-in-last-out
    stack.append(r)

    while len(stack) > 0:
        v = stack.pop()
        visited.append(v)

        if v.left is not None:
            stack.append(v.left)
        if v.right is not None:
            stack.append(v.right)

    while len(visited > 0):
        print(visited.pop())

# egen in-order løsning
def inorder(r):
    if r is None:
        return
    
    stack = [] #first-in-first-out
    parents = [] #last-in-fist-out
    visited = [] #fist-in-first-out
    stack.append(r)

    while len(stack) > 0:
        v = stack.pop()
        parents.append(v)
        if v.left is not None:
            stack.append(v.left)

    while len(parents) > 0:
        visited.append(parents.pop())

    if v.right is not None:
        stack.append(v.right)
    while len(stack) > 0:
        v = stack.pop()
        visited.append(v)
        if v.right is not None:
            stack.append(v.right)
    
    while len(visited) > 0:
        print(visited.pop())

#løsning1
'''
The Approach:

1.First visit (node not in passed):
-Push node back onto stack
-Push left child (to be processed first)
-Mark node as passed

2.Second visit (node in passed):
-Left subtree is done
-Visit/print the node
-Push right child for processing
'''
def inorder1(root):
    if root is None:
        return
    
    passed = set() #empty set
    stack = [] #containing root, last-in-first-out

    while len(stack) > 0:
        v = stack.pop()

        if v not in passed:
            stack.append(v)
            if v.left is not None:
                stack.append(v.left)
            passed.add(v)
        else:
            if v.right is not None:
                stack.append(v.right)
            #visit v