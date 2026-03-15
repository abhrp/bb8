"""
BB-8 Remote Control - Keyboard-driven driving.

Controls:
  Up Arrow    - Move forward (hold to drive)
  Down Arrow  - Move backward (hold to drive)
  Left Arrow  - Move left (hold to drive)
  Right Arrow - Move right (hold to drive)
  Spacebar    - Emergency stop
  ESC         - Quit and power down

Make sure BB-8 is awake (place on charger or shake) before running.
Requires macOS Accessibility permission for keyboard capture.
"""

import sys
import time

from pynput.keyboard import Key, Listener
from spherov2 import scanner
from spherov2.sphero_edu import SpheroEduAPI
from spherov2.types import Color

DRIVE_SPEED = 100
HEADING_INCREMENT = 30

heading = 0
speed = 0
running = True


def on_press(key):
    global heading, speed, running

    if key == Key.up:
        speed = DRIVE_SPEED
    elif key == Key.down:
        speed = -DRIVE_SPEED
    elif key == Key.left:
        heading = 270
        speed = DRIVE_SPEED
    elif key == Key.right:
        heading = 90
        speed = DRIVE_SPEED
    elif key == Key.space:
        speed = 0
    elif key == Key.esc:
        speed = 0
        running = False
        return False  # stops the listener


def on_release(key):
    global speed

    if key in (Key.up, Key.down, Key.left, Key.right):
        speed = 0


def main():
    global heading, speed, running

    print("BB-8 Remote Control")
    print("=" * 40)
    print("Controls:")
    print("  Up/Down    - Hold to drive forward/reverse")
    print("  Left/Right - Hold to drive left/right")
    print("  Space     - Emergency stop")
    print("  ESC       - Quit")
    print("=" * 40)
    print()
    print("Searching for BB-8... (make sure it's awake)")

    try:
        toy = scanner.find_toy(toy_name="BB-D3F9")
    except Exception as e:
        print(f"Could not find BB-8: {e}")
        print("Place BB-8 on charger or shake it, then retry.")
        sys.exit(1)

    print("Found BB-8! Connecting...")

    try:
        with SpheroEduAPI(toy) as droid:
            print("Connected!")

            # Calibration
            print("Calibration: align BB-8 so the blue tail light points at you...")
            droid.set_back_led(255)
            time.sleep(3)
            droid.set_back_led(0)
            print("Ready! Use arrow keys to drive.")

            droid.set_main_led(Color(r=0, g=255, b=0))

            listener = Listener(on_press=on_press, on_release=on_release)
            listener.daemon = True
            listener.start()

            while running:
                droid.set_heading(heading)
                droid.set_speed(speed)

                # LED color indicates state
                if speed == 0:
                    droid.set_main_led(Color(r=0, g=255, b=0))   # green = idle
                elif speed > 0:
                    droid.set_main_led(Color(r=0, g=0, b=255))   # blue = forward
                else:
                    droid.set_main_led(Color(r=255, g=165, b=0)) # orange = reverse

                print(f"\rHeading: {heading:3d}°  Speed: {speed:4d}  ", end="", flush=True)
                time.sleep(0.1)

            droid.stop_roll()
            print("\nPowering down...")

    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

    print("BB-8 powered down.")


if __name__ == "__main__":
    main()
