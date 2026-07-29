import random
import time

import pyautogui

screen_width, screen_height = pyautogui.size()
print("Mouse jiggler started. Press Ctrl+C in the terminal to stop.")
pyautogui.moveTo(x=screen_width // 2, y=screen_height // 2, duration=0.1)

try:
    while True:
        x = random.randint(0, 10)
        y = random.randint(0, 10)

        pyautogui.moveTo(x, y, duration=0.1)

        time.sleep(30)
except KeyboardInterrupt:
    print("\nMouse jiggler stopped.")
