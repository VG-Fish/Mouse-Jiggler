import random
import time

import pyautogui

screen_width, screen_height = pyautogui.size()
center_x, center_y = screen_width // 2, screen_height // 2
print("Mouse jiggler started. Press Ctrl+C in the terminal to stop.")

try:
    while True:
        x = random.randint(center_x - 10, center_x + 10)
        y = random.randint(center_y - 10, center_y + 10)

        pyautogui.moveTo(x, y, duration=0.1)

        time.sleep(30)
except KeyboardInterrupt:
    print("\nMouse jiggler stopped.")
