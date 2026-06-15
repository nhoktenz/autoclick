import pyautogui
import time
import keyboard
import random

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05

tasks = [
    {"name": "Button 1", "x": 520, "y": 512, "interval": 10},
    {"name": "Button 2", "x": 480, "y": 491, "interval": 30},
    {"name": "Button 3", "x": 561, "y": 484, "interval": 50},
]

def random_delay(base, percent=0.35):
    offset = base * percent
    return random.uniform(base - offset, base + offset)

for task in tasks:
    task["next_run"] = time.time() + random_delay(task["interval"])

paused = False

print("Started.")
print("Press F8 to pause/resume.")
print("Press ESC to quit.")

def human_click(x, y):
    # random position near the target
    target_x = x + random.randint(-5, 5)
    target_y = y + random.randint(-5, 5)

    # random movement speed
    move_time = random.uniform(0.18, 0.65)
    pyautogui.moveTo(target_x, target_y, duration=move_time)

    # small human pause before click
    time.sleep(random.uniform(0.05, 0.25))

    # random click hold duration
    pyautogui.mouseDown()
    time.sleep(random.uniform(0.08, 0.22))
    pyautogui.mouseUp()

    # small pause after click
    time.sleep(random.uniform(0.1, 0.4))

try:
    while True:
        if keyboard.is_pressed("esc"):
            print("Exiting...")
            break

        if keyboard.is_pressed("f8"):
            paused = not paused
            print("Paused" if paused else "Resumed")
            time.sleep(0.5)

        if not paused:
            now = time.time()

            # random task order so it is not always the same pattern
            random.shuffle(tasks)

            for task in tasks:
                if now >= task["next_run"]:
                    human_click(task["x"], task["y"])
                    print(f"Clicked {task['name']}")

                    # randomize next click time
                    task["next_run"] = time.time() + random_delay(task["interval"])

            # occasional random thinking pause
            if random.random() < 0.01:
                time.sleep(random.uniform(1, 3))

        time.sleep(random.uniform(0.05, 0.2))

except pyautogui.FailSafeException:
    print("Emergency stop: mouse moved to top-left corner.")