from tkinter import *
from tkinter import ttk

from components.GraphVisualize import GraphVisualize
from components.SymmetricTable import SymmetricTable
from Solver import Solver

alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

table = None
graph_entries = []
graph_frames = []
graph_canvas = None

def set_cnt_points():
    global table
    cnt = int(cnt_points_entry.get())
    if table is not None:
        table.destroy()
        result_label['text'] = 'Результат: '

    for frame in graph_frames:
        frame.destroy()

    graph_entries.clear()
    graph_frames.clear()

    table = SymmetricTable(root, first_frame, cnt)

    for i in range(cnt):
        elem_frame = ttk.Frame(second_frame, height=50, width=100)
        elem_frame.grid_rowconfigure(0)
        elem_frame.grid_columnconfigure(0)
        elem_frame.grid_columnconfigure(1)
        elem_label = ttk.Label(elem_frame, text=alphabet[i])
        elem_label.grid(row=0, column=0)
        elem_entry = ttk.Entry(elem_frame)
        elem_entry.grid(row=0, column=1)
        graph_entries.append(elem_entry)
        graph_frames.append(elem_frame)
        elem_frame.pack()

    global graph_canvas
    if graph_canvas is not None:
        graph_canvas.destroy()
        graph_canvas = None

def solve():
    global graph_canvas

    graph = [item.get() for item in graph_entries]
    solver = Solver(table.values, graph)
    result = solver.solve()
    result_label['text'] = 'Результат: ' + result
    table.set_names(result)
    graph_canvas = GraphVisualize(table, result, third_frame)

root = Tk()
root.title('Решатель задания №1 ЕГЭ по информатике')
root.geometry('1100x500')
root.grid_rowconfigure(0, weight=1)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=0)
root.grid_columnconfigure(2, weight=1)

first_frame = ttk.Frame(borderwidth=1, relief='solid', padding=(3, 3), height=70, width=30)
cnt_points_frame = ttk.Frame(first_frame, relief='solid', height=50, width=100)
cnt_points_frame.grid_rowconfigure(0, weight=1)
cnt_points_frame.grid_columnconfigure(0, weight=0)
cnt_points_frame.grid_columnconfigure(1, weight=1)
cnt_points_frame.grid_columnconfigure(2, weight=0)

cnt_points_label = ttk.Label(cnt_points_frame, text='Введите количество пунктов: ')
cnt_points_label.grid(row=0, column=0)

cnt_points_entry = ttk.Entry(cnt_points_frame)
cnt_points_entry.grid(row=0, column=1)

cnt_points_submit = ttk.Button(cnt_points_frame, text='Создать таблицу', command=set_cnt_points)
cnt_points_submit.grid(row=0, column=2)

cnt_points_frame.pack()
first_frame.grid(row=0, column=0, sticky='nsew', padx=8, pady=8)

table_submit = ttk.Button(first_frame, text='Запустить решатель', command=solve)
table_submit.pack()

result_frame = ttk.Frame(first_frame)
result_frame.grid_rowconfigure(0)
result_frame.grid_columnconfigure(0)
result_frame.grid_columnconfigure(1)
result_label = ttk.Label(result_frame, text='Результат: ', font=('Arial', 12))
result_label.grid(row=0, column=0)
result_frame.pack()

second_frame = ttk.Frame(borderwidth=1, relief='solid', padding=(3, 3), height=70, width=30)
left_label = ttk.Label(second_frame, text='Укажите связи пунктов на графе:')
left_label.pack()

second_frame.grid(row=0, column=1, sticky='ne', padx=8, pady=8)

third_frame = ttk.Frame(borderwidth=1, relief='solid', padding=(3, 3), height=70, width=30)
third_frame.grid(row=0, column=2, sticky='nsew', padx=8, pady=8)

root.mainloop()
