import ctypes
import keyboard  # pip install keyboard
import time

print("Press CTRL+SHIFT+X anytime to stop the prank!")

while True:
    # show popup
    ctypes.windll.user32.MessageBoxW(0, "💖 I LOVE YOU 💖", "Surprise!", 0)
    time.sleep(0.3)

    # secret escape condition
    if keyboard.is_pressed("ctrl+shift+x"):
        print("Prank stopped!")
        break
