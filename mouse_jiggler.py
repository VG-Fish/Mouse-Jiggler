import random
import time

import pyautogui

screen_width, screen_height = pyautogui.size()
print("Mouse jiggler started. Press Ctrl+C in the terminal to stop.")

try:
    while True:
        x = random.randint(0, int(screen_width * 0.75))
        y = random.randint(0, int(screen_height * 0.75))

        pyautogui.moveTo(x, y, duration=0.1)

        time.sleep(30)
except KeyboardInterrupt:
    print("\nMouse jiggler stopped.")
