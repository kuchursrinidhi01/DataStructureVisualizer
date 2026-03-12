class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


head = None


# ---------------- HELPERS ----------------

def get_list():
    elements = []
    current = head
    while current:
        elements.append(current.data)
        current = current.next
    return elements


def traverse():
    return get_list()


def clear():
    global head
    head = None


# ---------------- INSERT ----------------

def insert_head(value):
    global head
    new_node = Node(value)
    new_node.next = head
    head = new_node


def insert_tail(value):
    global head
    new_node = Node(value)

    if not head:
        head = new_node
        return

    current = head
    while current.next:
        current = current.next
    current.next = new_node


def insert_at(value, pos):
    global head

    if pos <= 0:
        insert_head(value)
        return

    current = head
    index = 0

    while current and index < pos - 1:
        current = current.next
        index += 1

    if current is None:
        insert_tail(value)
        return

    new_node = Node(value)
    new_node.next = current.next
    current.next = new_node


# ---------------- DELETE ----------------

def delete_head():
    global head
    if head:
        head = head.next


def delete_tail():
    global head
    if not head:
        return

    if not head.next:
        head = None
        return

    current = head
    while current.next.next:
        current = current.next
    current.next = None


def delete_at(pos):
    global head

    if pos <= 0:
        delete_head()
        return

    current = head
    index = 0

    while current and current.next and index < pos - 1:
        current = current.next
        index += 1

    if current and current.next:
        current.next = current.next.next
