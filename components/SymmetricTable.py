from tkinter import *
from tkinter import ttk

class SymmetricTable:
    def __init__(self, root, frame, points_cnt):
        self.__points_cnt = points_cnt

        self.root = root

        self.frame = ttk.Frame(frame)
        self.frame.pack(padx=10, pady=10)

        self.column_labels = []
        self.row_labels = []
        self.entries = {}
        self.create_table()

    @property
    def points_cnt(self):
        return self.__points_cnt

    def create_table(self):
        for j in range(self.points_cnt + 1):
            if j == 0:
                label = ttk.Label(self.frame, text="", width=8, anchor='center')
                label.grid(row=0, column=0, padx=1, pady=1)
            else:
                label = ttk.Label(self.frame, text=str(j), width=8, anchor='center')
                self.row_labels.append(label)
                label.grid(row=0, column=j, padx=1, pady=1)

        for i in range(1, self.points_cnt + 1):
            label = ttk.Label(self.frame, text=str(i), width=8)
            self.column_labels.append(label)
            label.grid(row=i, column=0, padx=1, pady=1)

            for j in range(1, self.points_cnt + 1):
                if i == j:
                    entry = ttk.Entry(self.frame, width=8, justify='center')
                    entry.insert(0, "")
                    entry.config(state='disabled')
                    entry.grid(row=i, column=j, padx=1, pady=1)
                elif i < j:
                    entry = ttk.Entry(self.frame, width=8, justify='center')
                    entry.grid(row=i, column=j, padx=1, pady=1)
                    entry.bind('<KeyRelease>', lambda e, row=i, col=j: self.on_entry_change(row, col))
                    self.entries[(i, j)] = entry
                else:
                    entry = ttk.Entry(self.frame, width=8, justify='center')
                    entry.config(state='readonly')
                    entry.grid(row=i, column=j, padx=1, pady=1)
                    self.entries[(i, j)] = entry

    def on_entry_change(self, row, col):
        value = self.entries[(row, col)].get()

        if (col, row) in self.entries:
            mirror_entry = self.entries[(col, row)]
            mirror_entry.config(state='normal')
            mirror_entry.delete(0, END)
            mirror_entry.insert(0, value)
            mirror_entry.config(state='readonly')

    @property
    def values(self):
        val = dict()
        for item in self.entries:
            s = self.entries[item].get()
            val[item] = None if s == '' else int(s)
        return val

    def destroy(self):
        self.frame.destroy()

    def set_names(self, names):
        for i in range(len(names)):
            self.column_labels[i]['text'] = names[i]
            self.row_labels[i]['text'] = names[i]
