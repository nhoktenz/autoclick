import pyautogui
import keyboard

def capture():
    x, y = pyautogui.position()
    print(f"Captured: X={x}, Y={y}")

keyboard.add_hotkey("f8", capture)

print("Press F8 to capture coordinates.")
print("Press ESC to quit.")

keyboard.wait("esc")

print("Exiting...")