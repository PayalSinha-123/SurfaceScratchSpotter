import tkinter as tk

class SurfaceScratchSpotter(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Surface Scratch Spotter [Python Tkinter]")
        self.geometry("840x520")
        self.configure(bg="#F0F4F8")
        self.resizable(False, False)

        self.scratches_found = 0
        self.total_scratches = 3

        self._build_ui()

    def _build_ui(self):
        header = tk.Frame(self, bg="#F0F4F8")
        header.pack(fill=tk.X, padx=24, pady=(20, 10))

        tk.Label(header, text="Surface Scratch Spotter Lab", font=("Segoe UI", 16, "bold"), fg="#1E293B", bg="#F0F4F8").pack(anchor="w")
        tk.Label(header, text="Detect and click surface defects on the manufactured metal panel.", font=("Segoe UI", 10), fg="#64748B", bg="#F0F4F8").pack(anchor="w")

        workspace = tk.Frame(self, bg="#F0F4F8")
        workspace.pack(fill=tk.BOTH, expand=True, padx=24, pady=(0, 10))

        container = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1)
        container.pack(side=tk.LEFT, padx=(0, 16), pady=10)

        self.canvas = tk.Canvas(container, width=440, height=360, bg="#94A3B8", highlightthickness=0)
        self.canvas.pack(padx=12, pady=12)
        self.canvas.bind("<Button-1>", self._on_canvas_click)

        # Draw illustrated metal panel texture
        self.canvas.create_line(50, 50, 390, 50, fill="#64748B", width=2)
        self.canvas.create_line(50, 180, 390, 180, fill="#64748B", width=2)

        # Hidden Scratches (x1, y1, x2, y2)
        self.scratch_coords = [(120, 80, 140, 95), (280, 200, 310, 208), (200, 300, 230, 312)]
        self.found_flags = [False, False, False]

        right_panel = tk.Frame(workspace, bg="white", relief=tk.SOLID, bd=1, width=300)
        right_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=10)
        right_panel.pack_propagate(False)

        tk.Label(right_panel, text="Inspection Status", font=("Segoe UI", 11, "bold"), fg="#1E293B", bg="white").pack(anchor="w", padx=16, pady=16)

        self.status_lbl = tk.Label(right_panel, text="Status: Tap metal panel to find 3 surface defects.", font=("Segoe UI", 9, "bold"), fg="#3B82F6", bg="white", wraplength=260, justify="left")
        self.status_lbl.pack(anchor="w", padx=16, pady=10)

    def _on_canvas_click(self, event):
        mx, my = event.x, event.y
        for i, (x1, y1, x2, y2) in enumerate(self.scratch_coords):
            if x1 <= mx <= x2 and y1 <= my <= y2 and not self.found_flags[i]:
                self.found_flags[i] = True
                self.scratches_found += 1
                self.canvas.create_line(x1, y1, x2, y2, fill="#EF4444", width=3)
                self.canvas.create_oval(x1-5, y1-5, x2+5, y2+5, outline="#EF4444", width=2)
                break

        if self.scratches_found == self.total_scratches:
            self.status_lbl.config(text="All surface defects detected successfully! Panel rejected.", fg="#10B981")
        else:
            self.status_lbl.config(text=f"Defects Found: {self.scratches_found} / {self.total_scratches}", fg="#3B82F6")

if __name__ == "__main__":
    SurfaceScratchSpotter().mainloop()
