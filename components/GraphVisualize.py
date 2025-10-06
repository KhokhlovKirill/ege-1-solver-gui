from tkinter import *

class GraphVisualize:
    def __init__(self, table, names, frame):
        canvas_size = 520
        node_radius = 18
        margin = 40
        self.graph_canvas = Canvas(frame, width=canvas_size, height=canvas_size, bg='#ffffff')
        self.graph_canvas.pack(fill='both', expand=True)

        n = table.points_cnt
        import math
        center = (canvas_size // 2, canvas_size // 2)
        radius = (canvas_size // 2) - margin
        positions = {}
        for i in range(1, n + 1):
            angle = 2 * math.pi * (i - 1) / n - math.pi / 2
            x = center[0] + int(radius * math.cos(angle))
            y = center[1] + int(radius * math.sin(angle))
            positions[i] = (x, y)
        for (i, j), w in table.values.items():
            if i < j and w is not None:
                x1, y1 = positions[i]
                x2, y2 = positions[j]
                self.graph_canvas.create_line(x1, y1, x2, y2, fill='#4a4a4a', width=2)
                mx, my = (x1 + x2) // 2, (y1 + y2) // 2
                self.graph_canvas.create_text(mx, my, text=str(w), fill='#1a73e8', font=('Arial', 10, 'bold'))

        for i in range(1, n + 1):
            x, y = positions[i]
            self.graph_canvas.create_oval(x - node_radius, y - node_radius, x + node_radius, y + node_radius, fill='#f0f0f0',
                                     outline='#333333', width=2)
            self.graph_canvas.create_text(x, y, text=names[i - 1], font=('Arial', 12, 'bold'))

    def destroy(self):
        self.graph_canvas.destroy()