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

def inorder(v):
    return




