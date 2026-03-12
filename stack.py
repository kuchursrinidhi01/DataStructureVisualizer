# ---------------- STACK LOGIC ----------------
stack = []
MAX_SIZE = None

def set_size(size):
    global MAX_SIZE
    MAX_SIZE = size
    stack.clear()  # reset stack when size changes

def push(value):
    if MAX_SIZE is None:
        print("Stack size not set")
        return False
    if len(stack) >= MAX_SIZE:
        print("Stack Overflow")
        return False
    stack.append(value)
    return True

def pop():
    if not stack:
        print("Stack Underflow")
        return False
    stack.pop()
    return True

def get_stack():
    return stack

def clear():  # <-- this is required for main.py reset
    stack.clear()
