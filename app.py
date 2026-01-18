import tkinter as tk
from tkinter import messagebox
import math
import random

class FrameAllocationApp:
    def __init__(self, root):
        self.root = root
        self.root.title("OS Frame Allocation Simulator")
        self.root.geometry("900x600")

        # --- System Variables ---
        self.total_mem = 1024  # KB
        self.frame_size = 32   # KB
        self.total_frames = self.total_mem // self.frame_size
        self.processes = []    # List of tuples: (name, size, color)
        
        # --- UI Layout ---
        self.setup_ui()

    def setup_ui(self):
        # Left Panel: Controls
        control_panel = tk.Frame(self.root, width=300, padx=20, pady=20, bg="#f0f0f0")
        control_panel.pack(side=tk.LEFT, fill=tk.Y)

        tk.Label(control_panel, text="System Config", font=("Arial", 14, "bold"), bg="#f0f0f0").pack(pady=10)
        
        tk.Label(control_panel, text=f"Total Memory: {self.total_mem} KB", bg="#f0f0f0").pack()
        tk.Label(control_panel, text=f"Frame Size: {self.frame_size} KB", bg="#f0f0f0").pack()
        tk.Label(control_panel, text=f"Total Frames: {self.total_frames}", bg="#f0f0f0").pack()

        tk.Label(control_panel, text="\nAdd Process", font=("Arial", 12, "bold"), bg="#f0f0f0").pack()
        tk.Label(control_panel, text="Process Name:", bg="#f0f0f0").pack()
        self.p_name_entry = tk.Entry(control_panel)
        self.p_name_entry.pack()

        tk.Label(control_panel, text="Size (KB):", bg="#f0f0f0").pack()
        self.p_size_entry = tk.Entry(control_panel)
        self.p_size_entry.pack()

        tk.Button(control_panel, text="Add & Allocate", command=self.add_process, bg="#4CAF50", fg="white", pady=5).pack(pady=20)
        tk.Button(control_panel, text="Reset Memory", command=self.reset_system, bg="#f44336", fg="white").pack()

        # Right Panel: Visualization
        self.viz_panel = tk.Frame(self.root, padx=20, pady=20)
        self.viz_panel.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)
        
        tk.Label(self.viz_panel, text="Physical Memory Frame Map", font=("Arial", 14, "bold")).pack(pady=10)
        self.canvas = tk.Canvas(self.viz_panel, width=500, height=400, bg="white", highlightthickness=1, highlightbackground="black")
        self.canvas.pack()

    def add_process(self):
        name = self.p_name_entry.get()
        try:
            size = int(self.p_size_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Enter a valid integer for size.")
            return

        if name and size > 0:
            color = "#%06x" % random.randint(0, 0xFFFFFF)
            self.processes.append({"name": name, "size": size, "color": color})
            self.render_frames()
        else:
            messagebox.showwarning("Warning", "Fields cannot be empty.")

    def render_frames(self):
        self.canvas.delete("all")
        if not self.processes:
            return

        # --- Methodology: Proportional Allocation Logic ---
        total_p_size = sum(p['size'] for p in self.processes)
        
        # Calculate shares
        start_frame = 0
        cols = 8
        rect_size = 50
        padding = 5

        for p in self.processes:
            # The Formula: (Process Size / Total Size) * Total Frames
            allocated_count = math.floor((p['size'] / total_p_size) * self.total_frames)
            
            # Draw the frames for this process
            for i in range(allocated_count):
                if (start_frame + i) < self.total_frames:
                    x = ((start_frame + i) % cols) * (rect_size + padding) + 20
                    y = ((start_frame + i) // cols) * (rect_size + padding) + 20
                    self.canvas.create_rectangle(x, y, x+rect_size, y+rect_size, fill=p['color'], outline="black")
                    self.canvas.create_text(x + rect_size/2, y + rect_size/2, text=p['name'], font=("Arial", 8))
            
            start_frame += allocated_count

    def reset_system(self):
        self.processes = []
        self.canvas.delete("all")
        self.p_name_entry.delete(0, tk.END)
        self.p_size_entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = FrameAllocationApp(root)
    root.mainloop()