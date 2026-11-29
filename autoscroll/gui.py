import tkinter as tk
from tkinter import ttk

from dialogs import show_help


class MainWindow:

    def __init__(self, root, controller):
        self.root = root
        self.controller = controller

        self.build()

    def build(self):

        self.root.title("Auto Reader")
        self.root.geometry("350x300")
        self.root.resizable(False, False)

        tk.Label(
            self.root,
            text="Modo de leitura"
        ).pack(pady=5)

        self.mode_var = tk.StringVar(value="Page Down")

        ttk.Radiobutton(
            self.root,
            text="Page Down",
            variable=self.mode_var,
            value="Page Down",
            command=self.update_mode
        ).pack(anchor="w", padx=20)

        ttk.Radiobutton(
            self.root,
            text="Scroll",
            variable=self.mode_var,
            value="Scroll",
            command=self.update_mode
        ).pack(anchor="w", padx=20)

        ttk.Radiobutton(
            self.root,
            text="Seta para baixo",
            variable=self.mode_var,
            value="Seta",
            command=self.update_mode
        ).pack(anchor="w", padx=20)

        tk.Label(
            self.root,
            text="Intervalo (segundos)"
        ).pack(pady=(15, 5))

        self.entry_interval = tk.Entry(
            self.root,
            justify="center"
        )

        self.entry_interval.insert(0, "5")
        self.entry_interval.pack()

        self.status = tk.Label(
            self.root,
            text="Status: Parado",
            fg="red"
        )

        self.status.pack(pady=15)

        tk.Button(
            self.root,
            text="Iniciar",
            width=15,
            command=self.start
        ).pack(pady=2)

        tk.Button(
            self.root,
            text="Parar",
            width=15,
            command=self.stop
        ).pack(pady=2)

        tk.Button(
            self.root,
            text="ℹ Atalhos",
            width=15,
            command=lambda: show_help(self.root)
        ).pack(pady=10)

    def update_mode(self):
        self.controller.mode = self.mode_var.get()

    def start(self):

        try:
            self.controller.interval = float(
                self.entry_interval.get()
            )
        except ValueError:
            self.controller.interval = 5
            self.entry_interval.delete(0, tk.END)
            self.entry_interval.insert(0, "5")

        self.controller.start()

        self.status.config(
            text="Status: Executando",
            fg="green"
        )

    def stop(self):

        self.controller.stop()

        self.status.config(
            text="Status: Parado",
            fg="red"
        )