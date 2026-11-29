import keyboard

def register_shortcuts(controller):

    keyboard.add_hotkey(
        "f8",
        lambda:
        controller.stop()
        if controller.running
        else controller.start()
    )

    keyboard.add_hotkey(
        "f9",
        lambda: keyboard.send("pagedown")
    )

    keyboard.add_hotkey(
        "f10",
        lambda: keyboard.send("pageup")
    )