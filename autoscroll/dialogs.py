import tkinter as tk


def show_help(parent):

    win = tk.Toplevel(parent)

    win.title("Atalhos")
    win.geometry("350x250")
    win.resizable(False, False)

    texto = """
ATALHOS

F8  - Iniciar / Parar

F9  - Próxima página

F10 - Página anterior

F11 - Modo Scroll

F12 - Modo Page Down

ESC - Fechar aplicativo
"""

    tk.Label(
        win,
        text=texto,
        justify="left"
    ).pack(
        padx=20,
        pady=20
    )