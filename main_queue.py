import tkinter as tk
import myqueue as queue

# ---------------- GLOBALS -----------------
ANIMATION_SPEED = 20
canvas_width = 900
canvas_height = 320
rect_width = 80
rect_height = 50
spacing = 20
start_x = 80

# ---------------- FUNCTIONS -----------------

def set_speed(value):
    global ANIMATION_SPEED
    ANIMATION_SPEED = int(value)
    speed_label.config(text=f"Speed: {ANIMATION_SPEED}")

def draw_queue():
    canvas.delete("all")
    elements = queue.get_queue()

    canvas.create_text(
        450, 30,
        text=f"QUEUE VISUALIZATION  |  Size: {len(elements)}",
        font=("Arial", 14, "bold")
    )

    x = start_x
    y = 200

    for index, item in enumerate(elements):

        # 🎨 Colors
        if index == 0 and len(elements) == 1:
            color = "plum"
        elif index == 0:
            color = "lightgreen"
        elif index == len(elements) - 1:
            color = "orange"
        else:
            color = "skyblue"

        # Rectangle
        canvas.create_rectangle(
            x, y,
            x + rect_width, y + rect_height,
            fill=color,
            width=2,
            tags=(f"node{index}",)
        )

        # Value text
        canvas.create_text(
            x + rect_width // 2,
            y + rect_height // 2,
            text=str(item),
            font=("Arial", 12, "bold"),
            tags=(f"node{index}",)
        )

        # FRONT label (tagged for animation)
        if index == 0:
            canvas.create_text(
                x + rect_width // 2,
                y - 20,
                text="FRONT",
                fill="green",
                font=("Arial", 10, "bold"),
                tags=("front_label",)
            )

        # REAR label
        if index == len(elements) - 1:
            canvas.create_text(
                x + rect_width // 2,
                y + rect_height + 25,
                text="REAR",
                fill="red",
                font=("Arial", 10, "bold")
            )

        # Index label
        canvas.create_text(
            x + rect_width // 2,
            y + rect_height + 10,
            text=f"Index {index}",
            fill="gray"
        )

        x += rect_width + spacing

    canvas.config(scrollregion=canvas.bbox("all"))


# ---------------- ANIMATIONS -----------------

def animate_enqueue(value):
    x = start_x - rect_width - spacing
    y = 200
    rect = canvas.create_rectangle(x, y, x+rect_width, y+rect_height, fill="green")
    text = canvas.create_text(x+rect_width/2, y+rect_height/2, text=str(value))

    def move_right():
        nonlocal x
        target_x = start_x + (len(queue.get_queue())-1)*(rect_width+spacing)
        if x < target_x:
            canvas.move(rect, 6, 0)
            canvas.move(text, 6, 0)
            x += 6
            root.after(ANIMATION_SPEED, move_right)
        else:
            draw_queue()

    move_right()

def animate_dequeue():
    elements = queue.get_queue()
    if not elements:
        return

    front_items = canvas.find_withtag("node0")
    front_label = canvas.find_withtag("front_label")

    if not front_items:
        draw_queue()
        front_items = canvas.find_withtag("node0")
        front_label = canvas.find_withtag("front_label")

    # Highlight front element
    for item in front_items:
        canvas.itemconfig(item, fill="red")

    # Target X position for FRONT label (next node)
    if len(elements) > 1:
        next_node = canvas.find_withtag("node1")
        next_coords = canvas.coords(next_node[0])
        target_label_x = next_coords[0] + rect_width // 2
    else:
        target_label_x = None

    def fall_down():
        for item in front_items:
            canvas.move(item, 0, 5)

        coords = canvas.coords(front_items[0])
        if coords[1] < 350:
            root.after(ANIMATION_SPEED, fall_down)
        else:
            for item in front_items:
                canvas.delete(item)
            move_front_label()

    def move_front_label():
        if not front_label or target_label_x is None:
            draw_queue()
            return

        label_coords = canvas.coords(front_label[0])
        if label_coords[0] < target_label_x:
            canvas.move(front_label, 5, 0)
            root.after(ANIMATION_SPEED, move_front_label)
        else:
            draw_queue()

    fall_down()


# ---------------- BUTTON ACTIONS -----------------

def on_enqueue():
    value = entry.get()
    if not value.isdigit():
        status_label.config(text="Enter valid number", fg="red")
        return

    if queue.enqueue(int(value)):
        animate_enqueue(int(value))
        status_label.config(text=f"Enqueued {value}", fg="green")
    else:
        status_label.config(text="Queue Overflow!", fg="red")

    entry.delete(0, tk.END)

def on_dequeue():
    if not queue.get_queue():
        status_label.config(text="Queue Underflow!", fg="red")
        return

    status_label.config(text="Dequeuing element...", fg="blue")

    animate_dequeue()
    queue.dequeue()

    root.after(800, lambda: status_label.config(text="Dequeue complete", fg="green"))


def on_reset():
    queue.clear()
    draw_queue()
    status_label.config(text="Queue cleared", fg="blue")

def set_queue_size():
    size = size_entry.get()
    if not size.isdigit() or int(size) <= 0:
        status_label.config(text="Enter valid size", fg="red")
        return
    queue.set_size(int(size))
    status_label.config(text=f"Queue size set to {size}", fg="green")
    enqueue_btn.config(state="normal")
    draw_queue()

# ---------------- UI -----------------

root = tk.Tk()
root.title("Queue Visualizer")
root.geometry("950x550")

size_entry = tk.Entry(root)
size_entry.pack(pady=5)
size_entry.insert(0, "10")
tk.Button(root, text="Set Queue Size", command=set_queue_size).pack()

entry = tk.Entry(root)
entry.pack(pady=5)

controls_frame = tk.Frame(root)
controls_frame.pack(pady=5)

enqueue_btn = tk.Button(controls_frame, text="Enqueue", command=on_enqueue, state="disabled")
enqueue_btn.pack(side=tk.LEFT, padx=5)
tk.Button(controls_frame, text="Dequeue", command=on_dequeue).pack(side=tk.LEFT, padx=5)
tk.Button(controls_frame, text="Reset Queue", command=on_reset).pack(side=tk.LEFT, padx=5)

status_label = tk.Label(root, text="", fg="blue")
status_label.pack(pady=5)

canvas_frame = tk.Frame(root)
canvas_frame.pack(pady=10)

scroll = tk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL)
scroll.pack(side=tk.BOTTOM, fill=tk.X)

canvas = tk.Canvas(canvas_frame, width=canvas_width, height=canvas_height,
                   bg="white", xscrollcommand=scroll.set)
canvas.pack(side=tk.LEFT)
scroll.config(command=canvas.xview)

speed_scale = tk.Scale(root, from_=5, to=50, orient=tk.HORIZONTAL,
                       label="Animation Speed (Lower = Faster)", command=set_speed)
speed_scale.set(20)
speed_scale.pack()

speed_label = tk.Label(root, text=f"Speed: {ANIMATION_SPEED}")
speed_label.pack()

root.mainloop()
