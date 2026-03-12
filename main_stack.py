import tkinter as tk
import stack  # make sure stack.py is in the same folder

# ----------------- GLOBALS -----------------
ANIMATION_SPEED = 20  # default animation speed
rectangles = []
texts = []

# Canvas and stack drawing settings
canvas_width = 500
canvas_height = 400  # visible area
rect_height = 30
spacing = 10
start_y = 650 - 50  # virtual start y for drawing full stack

# ----------------- FUNCTIONS -----------------

def set_speed(value):
    global ANIMATION_SPEED
    ANIMATION_SPEED = int(value)
    speed_label.config(text=f"Speed: {ANIMATION_SPEED}")


def draw_stack():
    canvas.delete("all")
    rectangles.clear()
    texts.clear()

    elements = stack.get_stack()
    y = start_y

    for index, item in enumerate(elements):
        # Highlight TOP element
        color = "orange" if index == len(elements) - 1 else "skyblue"

        rect = canvas.create_rectangle(
            150, y - rect_height,
            350, y,
            fill=color,
            outline="black"
        )

        txt = canvas.create_text(
            250, y - rect_height // 2,
            text=str(item),
            font=("Arial", 12, "bold")
        )

        rectangles.append(rect)
        texts.append(txt)

        # 🔝 TOP label
        if index == len(elements) - 1:
            canvas.create_text(
                380, y - rect_height // 2,
                text="TOP",
                fill="green",
                font=("Arial", 11, "bold")
            )

        y -= (rect_height + spacing)

    # Title
    canvas.create_text(250, 30, text="STACK", font=("Arial", 15, "bold"))

    # Update scrollable area
    canvas.config(scrollregion=canvas.bbox("all"))



def animate_push(value):
    y = start_y + 30  # start below stack
    rect = canvas.create_rectangle(150, y-rect_height, 350, y, fill="orange")
    text = canvas.create_text(250, y-rect_height//2, text=str(value))

    def move_up():
        nonlocal y
        target = start_y - (len(stack.get_stack()) - 1) * (rect_height + spacing)
        if y > target:
            canvas.move(rect, 0, -5)
            canvas.move(text, 0, -5)
            y -= 5
            root.after(ANIMATION_SPEED, move_up)
        else:
            draw_stack()

    move_up()


def animate_pop():
    if not rectangles:
        return
    rect = rectangles[-1]
    text = texts[-1]
    y = canvas.coords(rect)[3]

    def move_down():
        nonlocal y
        if y < start_y + 30:
            canvas.move(rect, 0, 5)
            canvas.move(text, 0, 5)
            y += 5
            root.after(ANIMATION_SPEED, move_down)
        else:
            canvas.delete(rect)
            canvas.delete(text)
            rectangles.pop()
            texts.pop()
            draw_stack()

    move_down()


def on_push():
    value = entry.get()
    if not value.isdigit():
        status_label.config(text="Enter a valid number", fg="red")
        return
    if stack.push(int(value)):
        animate_push(int(value))
        status_label.config(text=f"Pushed {value}", fg="green")
    else:
        status_label.config(text="Stack Overflow", fg="red")
    entry.delete(0, tk.END)


def on_pop():
    if stack.pop():
        animate_pop()
        status_label.config(text="Popped element", fg="green")
    else:
        status_label.config(text="Stack Underflow", fg="red")


def on_reset():
    stack.clear()
    draw_stack()
    status_label.config(text="Stack cleared", fg="blue")


def set_stack_size():
    size = size_entry.get()
    if not size.isdigit() or int(size) <= 0:
        status_label.config(text="Enter a valid stack size", fg="red")
        return
    stack.set_size(int(size))
    status_label.config(text=f"Stack size set to {size}", fg="green")
    push_btn.config(state="normal")
    draw_stack()


# ----------------- UI -----------------

root = tk.Tk()
root.title("Stack Visualizer")
root.geometry("550x800")

# Stack size input
size_entry = tk.Entry(root)
size_entry.pack(pady=5)
size_entry.insert(0, "15")  # default stack size

tk.Button(root, text="Set Stack Size", command=set_stack_size).pack(pady=5)

# Value entry for push
entry = tk.Entry(root)
entry.pack(pady=5)

# Buttons
controls_frame = tk.Frame(root)
controls_frame.pack(pady=5)

push_btn = tk.Button(controls_frame, text="Push", command=on_push, state="disabled")
push_btn.pack(side=tk.LEFT, padx=5)

tk.Button(controls_frame, text="Pop", command=on_pop).pack(side=tk.LEFT, padx=5)
tk.Button(controls_frame, text="Reset Stack", command=on_reset).pack(side=tk.LEFT, padx=5)

# Status label
status_label = tk.Label(root, text="", fg="blue")
status_label.pack(pady=5)

# ----------------- Canvas with scrollbar -----------------

canvas_frame = tk.Frame(root)
canvas_frame.pack(pady=10)

v_scroll = tk.Scrollbar(canvas_frame, orient=tk.VERTICAL)
v_scroll.pack(side=tk.RIGHT, fill=tk.Y)

canvas = tk.Canvas(canvas_frame, width=canvas_width, height=canvas_height,
                   bg="white", yscrollcommand=v_scroll.set)
canvas.pack(side=tk.LEFT)

v_scroll.config(command=canvas.yview)

# mouse wheel scroll
def _on_mousewheel(event):
    canvas.yview_scroll(-1 * int(event.delta / 120), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

# ----------------- Animation speed slider -----------------

speed_scale = tk.Scale(root, from_=5, to=50, orient=tk.HORIZONTAL,
                       label="Animation Speed (Lower = Faster)", command=set_speed)
speed_scale.set(20)
speed_scale.pack(pady=5)

speed_label = tk.Label(root, text=f"Speed: {ANIMATION_SPEED}")
speed_label.pack(pady=5)

# ----------------- RUN APP -----------------
root.mainloop()
