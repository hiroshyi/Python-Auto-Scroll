import threading
import time
import pyautogui

class ReadingController:

    def __init__(self):
        self.running = False
        self.mode = "Page Down"
        self.interval = 5

    def start(self):
        if not self.running:
            self.running = True
            threading.Thread(
                target=self.worker,
                daemon=True
            ).start()

    def stop(self):
        self.running = False

    def worker(self):

        while self.running:

            if self.mode == "Page Down":
                pyautogui.press("pagedown")

            elif self.mode == "Scroll":
                pyautogui.scroll(-5)

            elif self.mode == "Seta":
                pyautogui.press("down")

            time.sleep(self.interval)