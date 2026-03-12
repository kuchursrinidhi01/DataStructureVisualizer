import tkinter as tk
import linkedlist as ll

ANIMATION_SPEED = 20

rectangles = []
texts = []
arrows = []

canvas_width = 1100
canvas_height = 250
rect_width = 60
rect_height = 30
spacing = 40
start_x = 50
start_y = 100


def set_speed(value):
    global ANIMATION_SPEED
    ANIMATION_SPEED = int(value)
    speed_label.config(text=f"Speed: {ANIMATION_SPEED}")


def draw_list(highlight_index=None):
    canvas.delete("all")
    nodes = ll.get_list()  # get all node values

    x = start_x
    y = start_y

    node_width = rect_width
    node_height = rect_height
    spacing = 40  # space between nodes

    # Title
    canvas.create_text(500, 40,
                       text=f"SINGLY LINKED LIST | Size: {len(nodes)}",
                       font=("Arial", 14, "bold"))

    for index, value in enumerate(nodes):

        # 🎨 Highlight node during traversal
        color = "yellow" if index == highlight_index else "skyblue"

        # Node rectangle
        canvas.create_rectangle(x, y, x + node_width, y + node_height,
                                fill=color, width=2)

        # Node value
        canvas.create_text(x + node_width//2, y + node_height//2,
                           text=str(value), font=("Arial", 12, "bold"))

        # Index label
        canvas.create_text(x + node_width//2, y + node_height + 15,
                           text=f"Index {index}", fill="gray")

        # ---------- HEAD / TAIL POINTERS ----------
        if len(nodes) == 1 and index == 0:
            # single node → combined label
            canvas.create_text(x + node_width//2, y - 35,
                               text="HEAD / TAIL", fill="purple",
                               font=("Arial", 12, "bold"))
            canvas.create_line(x + node_width//2, y - 25,
                               x + node_width//2, y,
                               arrow=tk.LAST, fill="purple", width=2)

        else:
            if index == 0:
                # HEAD
                canvas.create_text(x + node_width//2, y - 35,
                                   text="HEAD", fill="darkgreen",
                                   font=("Arial", 12, "bold"))
                canvas.create_line(x + node_width//2, y - 25,
                                   x + node_width//2, y,
                                   arrow=tk.LAST, fill="darkgreen", width=2)

            if index == len(nodes) - 1:
                # TAIL
                canvas.create_text(x + node_width//2, y - 35,
                                   text="TAIL", fill="darkred",
                                   font=("Arial", 12, "bold"))
                canvas.create_line(x + node_width//2, y - 25,
                                   x + node_width//2, y,
                                   arrow=tk.LAST, fill="darkred", width=2)

        # Arrow to next node
        if index < len(nodes) - 1:
            canvas.create_line(x + node_width, y + node_height//2,
                               x + node_width + spacing, y + node_height//2,
                               arrow=tk.LAST, width=2)

        x += node_width + spacing

    # Enable horizontal scroll
    canvas.config(scrollregion=canvas.bbox("all"))



def animate_traversal():
    nodes = ll.traverse()
    if not nodes:
        return

    def visit(i=0):
        if i < len(nodes):
            draw_list(highlight_index=i)
            root.after(ANIMATION_SPEED * 5, lambda: visit(i + 1))
        else:
            draw_list()  # reset after traversal

    visit()



# ---------------- BUTTON ACTIONS ----------------

def on_insert_head():
    val = entry_value.get()
    if val.isdigit():
        ll.insert_head(int(val))
        draw_list()
    entry_value.delete(0, tk.END)


def on_insert_tail():
    val = entry_value.get()
    if val.isdigit():
        ll.insert_tail(int(val))
        draw_list()
    entry_value.delete(0, tk.END)


def on_insert_pos():
    val = entry_value.get()
    pos = entry_pos.get()
    if val.isdigit() and pos.isdigit():
        ll.insert_at(int(val), int(pos))
        draw_list()
    entry_value.delete(0, tk.END)
    entry_pos.delete(0, tk.END)


def on_delete_head():
    ll.delete_head()
    draw_list()


def on_delete_tail():
    ll.delete_tail()
    draw_list()


def on_delete_pos():
    pos = entry_pos.get()
    if pos.isdigit():
        ll.delete_at(int(pos))
        draw_list()
    entry_pos.delete(0, tk.END)


def on_traverse():
    animate_traversal()


def on_reset():
    ll.clear()
    draw_list()


# ---------------- UI ----------------

root = tk.Tk()
root.title("Linked List Visualizer")
root.geometry("1200x400")

frame_inputs = tk.Frame(root)
frame_inputs.pack(pady=5)

tk.Label(frame_inputs, text="Value:").pack(side=tk.LEFT)
entry_value = tk.Entry(frame_inputs, width=5)
entry_value.pack(side=tk.LEFT, padx=5)

tk.Label(frame_inputs, text="Position:").pack(side=tk.LEFT)
entry_pos = tk.Entry(frame_inputs, width=5)
entry_pos.pack(side=tk.LEFT, padx=5)

frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=5)

buttons = [
    ("Insert Head", on_insert_head),
    ("Insert Tail", on_insert_tail),
    ("Insert at Pos", on_insert_pos),
    ("Delete Head", on_delete_head),
    ("Delete Tail", on_delete_tail),
    ("Delete at Pos", on_delete_pos),
    ("Traverse", on_traverse),
    ("Reset", on_reset),
]

for text, cmd in buttons:
    tk.Button(frame_buttons, text=text, command=cmd).pack(side=tk.LEFT, padx=5)

canvas_frame = tk.Frame(root)
canvas_frame.pack(pady=10)

h_scroll = tk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL)
h_scroll.pack(side=tk.BOTTOM, fill=tk.X)

canvas = tk.Canvas(canvas_frame, width=canvas_width, height=canvas_height,
                   bg="white", xscrollcommand=h_scroll.set)
canvas.pack(side=tk.LEFT)

h_scroll.config(command=canvas.xview)

speed_scale = tk.Scale(root, from_=5, to=50, orient=tk.HORIZONTAL,
                       label="Animation Speed", command=set_speed)
speed_scale.set(20)
speed_scale.pack()

speed_label = tk.Label(root, text=f"Speed: {ANIMATION_SPEED}")
speed_label.pack()

draw_list()
root.mainloop()
