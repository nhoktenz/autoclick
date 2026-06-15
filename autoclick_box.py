import pyautogui
import time
import keyboard
import random

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05

RUN_TIME_RANGE = (180, 300)      # 3-5 minutes
BREAK_TIME_RANGE = (30, 120)    # 30-120 seconds

tasks = [
    {
        "name": "Button 1",
        "area": {"left": 470, "right": 640, "top": 505, "bottom": 570},
        "interval": 10
    },
    {
        "name": "Button 2",
        "area": {"left": 470, "right": 640, "top": 505, "bottom": 570},
        "interval": 30
    },
    {
        "name": "Button 3",
        "area": {"left": 470, "right": 640, "top": 505, "bottom": 570},
        "interval": 50
    },
]

def random_range(seconds_range):
    return random.uniform(seconds_range[0], seconds_range[1])

def random_delay(base, percent=0.35):
    offset = base * percent
    return random.uniform(base - offset, base + offset)

for task in tasks:
    task["next_run"] = time.time() + random_delay(task["interval"])

paused = False
human_break = False

next_break_time = time.time() + random_range(RUN_TIME_RANGE)
break_end_time = 0

print("Started.")
print("Press F8 to pause/resume.")
print("Press ESC to quit.")
print("Move mouse to top-left corner for emergency stop.")

def human_click_area(area):
    x = random.randint(area["left"], area["right"])
    y = random.randint(area["top"], area["bottom"])

    pyautogui.moveTo(
        x,
        y,
        duration=random.uniform(0.2, 0.8)
    )

    time.sleep(random.uniform(0.05, 0.25))

    pyautogui.mouseDown()
    time.sleep(random.uniform(0.08, 0.22))
    pyautogui.mouseUp()

    time.sleep(random.uniform(0.1, 0.4))

    return x, y

try:
    while True:
        if keyboard.is_pressed("esc"):
            print("Exiting...")
            break

        if keyboard.is_pressed("f8"):
            paused = not paused
            print("Paused" if paused else "Resumed")
            time.sleep(0.5)

        now = time.time()

        if not human_break and now >= next_break_time:
            human_break = True

            break_duration = random_range(BREAK_TIME_RANGE)
            break_end_time = now + break_duration

            print(
                f"[{time.strftime('%H:%M:%S')}] "
                f"Taking a break for {break_duration:.0f} seconds"
            )

        if human_break and now >= break_end_time:
            human_break = False

            next_run_duration = random_range(RUN_TIME_RANGE)
            next_break_time = now + next_run_duration

            print(
                f"[{time.strftime('%H:%M:%S')}] "
                f"Back to work for {next_run_duration:.0f} seconds"
            )

        if not paused and not human_break:
            now = time.time()

            random.shuffle(tasks)

            for task in tasks:
                if now >= task["next_run"]:
                    x, y = human_click_area(task["area"])
                    print(
                        f"[{time.strftime('%H:%M:%S')}] "
                        f"Clicked at X={x}, Y={y}"
                    )

                    task["next_run"] = time.time() + random_delay(task["interval"])

            if random.random() < 0.01:
                time.sleep(random.uniform(1, 3))

        time.sleep(random.uniform(0.05, 0.2))

except pyautogui.FailSafeException:
    print("Emergency stop: mouse moved to top-left corner.")