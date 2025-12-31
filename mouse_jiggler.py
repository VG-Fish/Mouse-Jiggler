import random
import time

import pyautogui

screen_width, screen_height = pyautogui.size()
print("Mouse jiggler started. Press Ctrl+C in the terminal to stop.")

try:
    while True:
        x = random.randint(0, screen_width)
        y = random.randint(0, screen_height)

        pyautogui.moveTo(x, y, duration=0.1)

        time.sleep(30)
except KeyboardInterrupt:
    print("\nMouse jiggler stopped.")
