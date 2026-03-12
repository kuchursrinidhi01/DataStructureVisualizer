queue = []
MAX_SIZE = None

def set_size(size):
    global MAX_SIZE
    MAX_SIZE = size
    queue.clear()

def enqueue(value):
    if MAX_SIZE is None:
        print("Queue size not set")
        return False
    if len(queue) >= MAX_SIZE:
        print("Queue Overflow")
        return False
    queue.append(value)
    return True

def dequeue():
    if not queue:
        print("Queue Underflow")
        return False
    queue.pop(0)
    return True

def get_queue():
    return queue

def clear():
    queue.clear()
