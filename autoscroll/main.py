import tkinter as tk

from controller import ReadingController
from gui import MainWindow
from shortcuts import register_shortcuts

controller = ReadingController()

register_shortcuts(controller)

root = tk.Tk()

app = MainWindow(
    root,
    controller
)

root.mainloop()
