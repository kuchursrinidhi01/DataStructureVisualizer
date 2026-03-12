import tkinter as tk
from tkinter import ttk
import stack
import myqueue as queue
import linkedlist as ll

# Import LinkedListFrame from earlier
# If you saved the class I gave in linkedlist_frame.py:
from linkedlist_frame import LinkedListFrame

# ---------------- GLOBALS -----------------
ANIMATION_SPEED = 20

# ---------------- STACK FRAME -----------------
class StackFrame(tk.Frame):
    def __init__(self, parent, status_label):
        super().__init__(parent)
        self.status_label = status_label
        self.rectangles = []
        self.texts = []
        self.stack = stack.stack
        self.MAX_SIZE = stack.MAX_SIZE

        # Stack size input
        size_frame = tk.Frame(self)
        size_frame.pack(pady=5)
        tk.Label(size_frame, text="Stack Size:").pack(side=tk.LEFT)
        self.size_entry = tk.Entry(size_frame, width=5)
        self.size_entry.pack(side=tk.LEFT, padx=5)
        tk.Button(size_frame, text="Set Size", command=self.set_stack_size).pack(side=tk.LEFT, padx=5)

        # Value entry
        entry_frame = tk.Frame(self)
        entry_frame.pack(pady=5)
        tk.Label(entry_frame, text="Value:").pack(side=tk.LEFT)
        self.entry_value = tk.Entry(entry_frame, width=5)
        self.entry_value.pack(side=tk.LEFT, padx=5)

        # Buttons
        self.controls_frame = tk.Frame(self)
        self.controls_frame.pack(pady=5)
        tk.Button(self.controls_frame, text="Push", command=self.on_push).pack(side=tk.LEFT, padx=5)
        tk.Button(self.controls_frame, text="Pop", command=self.on_pop).pack(side=tk.LEFT, padx=5)
        tk.Button(self.controls_frame, text="Reset", command=self.on_reset).pack(side=tk.LEFT, padx=5)

        # Canvas
        self.canvas = tk.Canvas(self, width=500, height=400, bg="white")
        self.canvas.pack(pady=10)

        self.draw_stack()

    def set_stack_size(self):
        size = self.size_entry.get()
        if not size.isdigit() or int(size)<=0:
            self.status_label.config(text="Enter valid stack size", fg="red")
            return
        stack.set_size(int(size))
        self.status_label.config(text=f"Stack size set to {size}", fg="green")
        self.draw_stack()

    def draw_stack(self):
        self.canvas.delete("all")
        y = 350
        for index, val in enumerate(stack.get_stack()):
            color = "orange" if index == len(stack.get_stack())-1 else "skyblue"
            rect = self.canvas.create_rectangle(150, y-30, 350, y, fill=color)
            txt = self.canvas.create_text(250, y-15, text=str(val))
            y -= 35

    def on_push(self):
        val = self.entry_value.get()
        if not val.isdigit():
            self.status_label.config(text="Enter a valid number", fg="red")
            return
        if stack.push(int(val)):
            self.status_label.config(text=f"Pushed {val}", fg="green")
            self.draw_stack()
        else:
            self.status_label.config(text="Stack Overflow", fg="red")
        self.entry_value.delete(0, tk.END)

    def on_pop(self):
        if stack.pop():
            self.status_label.config(text="Popped element", fg="green")
            self.draw_stack()
        else:
            self.status_label.config(text="Stack Underflow", fg="red")

    def on_reset(self):
        stack.stack.clear()
        self.draw_stack()
        self.status_label.config(text="Stack cleared", fg="blue")

# ---------------- QUEUE FRAME -----------------
class QueueFrame(tk.Frame):
    def __init__(self, parent, status_label):
        super().__init__(parent)
        self.status_label = status_label
        self.deleting_item = None  # for animation

        # Queue size
        size_frame = tk.Frame(self)
        size_frame.pack(pady=5)
        tk.Label(size_frame, text="Queue Size:").pack(side=tk.LEFT)
        self.size_entry = tk.Entry(size_frame, width=5)
        self.size_entry.pack(side=tk.LEFT, padx=5)
        tk.Button(size_frame, text="Set Size", command=self.set_queue_size).pack(side=tk.LEFT, padx=5)

        # Value entry
        entry_frame = tk.Frame(self)
        entry_frame.pack(pady=5)
        tk.Label(entry_frame, text="Value:").pack(side=tk.LEFT)
        self.entry_value = tk.Entry(entry_frame, width=5)
        self.entry_value.pack(side=tk.LEFT, padx=5)

        # Buttons
        controls = tk.Frame(self)
        controls.pack(pady=5)
        tk.Button(controls, text="Enqueue", command=self.on_enqueue).pack(side=tk.LEFT, padx=5)
        tk.Button(controls, text="Dequeue", command=self.on_dequeue).pack(side=tk.LEFT, padx=5)
        tk.Button(controls, text="Reset", command=self.on_reset).pack(side=tk.LEFT, padx=5)

        # Canvas
        self.canvas = tk.Canvas(self, width=850, height=350, bg="white")
        self.canvas.pack(pady=10)

        self.draw_queue()

    # ---------------- DRAW QUEUE ----------------
    def draw_queue(self):
        self.canvas.delete("all")
        elements = queue.get_queue()
        x = 60
        y = 140

        for index, val in enumerate(elements):
            if index == 0 and len(elements) == 1:
                color = "plum"
            elif index == 0:
                color = "lightgreen"
            elif index == len(elements)-1:
                color = "orange"
            else:
                color = "skyblue"

            rect = self.canvas.create_rectangle(x, y, x+80, y+50, fill=color)
            self.canvas.create_text(x+40, y+25, text=str(val), font=("Arial", 12, "bold"))

            # FRONT label
            if index == 0:
                self.canvas.create_text(x+40, y-20, text="FRONT", fill="green",
                                        font=("Arial", 12, "bold"))

            # REAR label
            if index == len(elements)-1:
                self.canvas.create_text(x+40, y+70, text="REAR", fill="red",
                                        font=("Arial", 12, "bold"))

            # Index
            self.canvas.create_text(x+40, y+60, text=f"Index {index}", fill="gray")

            x += 100

        # Draw deleting element animation if exists
        if self.deleting_item:
            self.canvas.coords(self.deleting_item, 200, self.delete_y)
            self.delete_y += 5
            if self.delete_y < 300:
                self.after(20, self.animate_delete)
            else:
                self.canvas.delete(self.deleting_item)
                self.deleting_item = None
                self.draw_queue()

    # ---------------- OPERATIONS ----------------
    def on_enqueue(self):
        val = self.entry_value.get()
        if not val.isdigit():
            self.status_label.config(text="Enter valid number", fg="red")
            return

        if queue.enqueue(int(val)):
            self.status_label.config(text=f"Enqueued {val}", fg="green")
            self.draw_queue()
        else:
            self.status_label.config(text="Queue Overflow!", fg="red")

        self.entry_value.delete(0, tk.END)

    def on_dequeue(self):
        elements = queue.get_queue()
        if not elements:
            self.status_label.config(text="Queue Underflow!", fg="red")
            return

        # Create animated falling element
        value = elements[0]
        self.deleting_item = self.canvas.create_text(200, 140, text=str(value),
                                                     font=("Arial", 14, "bold"),
                                                     fill="red")
        self.delete_y = 140

        queue.dequeue()
        self.status_label.config(text=f"Dequeued {value}", fg="green")
        self.animate_delete()

    def animate_delete(self):
        self.draw_queue()

    def on_reset(self):
        queue.clear()
        self.draw_queue()
        self.status_label.config(text="Queue cleared", fg="blue")

    def set_queue_size(self):
        size = self.size_entry.get()
        if not size.isdigit() or int(size) <= 0:
            self.status_label.config(text="Enter valid queue size", fg="red")
            return
        queue.set_size(int(size))
        self.status_label.config(text=f"Queue size set to {size}", fg="green")
        self.draw_queue()


# ---------------- MAIN -----------------
root = tk.Tk()
root.title("Data Structure Visualizer")
root.geometry("1000x600")

# Status label
status_label = tk.Label(root, text="", fg="blue")
status_label.pack(pady=5)

# Notebook for tabs
notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True)

# Frames for each DS
stack_frame = StackFrame(notebook, status_label)
queue_frame = QueueFrame(notebook, status_label)
linkedlist_frame = LinkedListFrame(notebook, status_label)

notebook.add(stack_frame, text="Stack")
notebook.add(queue_frame, text="Queue")
notebook.add(linkedlist_frame, text="Linked List")

root.mainloop()
