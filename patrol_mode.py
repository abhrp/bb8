"""
BB-8 Patrol Mode - Autonomous driving with collision detection.

BB-8 drives forward autonomously, detects walls/obstacles via the
accelerometer, and recalculates its route after each collision.

Press Ctrl+C to stop.

Make sure BB-8 is awake (place on charger or shake) before running.
"""

import random
import sys
import time

from spherov2 import scanner
from spherov2.sphero_edu import SpheroEduAPI
from spherov2.types import Color

# Tunable constants — adjust for your surface type
# Carpet: ~1.5, Hard floor: ~2.0, Bumpy floor: ~3.0
COLLISION_THRESHOLD = 2.0  # g-force

PATROL_SPEED = 80
BACKUP_SPEED = 60
BACKUP_DURATION = 1.0    # seconds to reverse after collision
HEADING_CHANGE_MIN = 90  # min random turn after collision (degrees)
HEADING_CHANGE_MAX = 270  # max random turn after collision (degrees)
POLL_INTERVAL = 0.1       # sensor polling rate (seconds)

COLOR_PATROL = Color(r=0, g=0, b=255)     # blue = patrolling
COLOR_COLLISION = Color(r=255, g=0, b=0)  # red = collision detected
COLOR_IDLE = Color(r=0, g=255, b=0)       # green = stopped


def detect_collision(droid):
    """Check if accelerometer readings indicate a collision."""
    try:
        accel = droid.get_acceleration()
        return abs(accel['x']) > COLLISION_THRESHOLD or abs(accel['y']) > COLLISION_THRESHOLD
    except Exception:
        return False


def handle_collision(droid, current_heading):
    """React to a collision: stop, back up, pick a new heading."""
    print("  Collision detected! Rerouting...")

    # Visual alert
    droid.set_main_led(COLOR_COLLISION)
    droid.set_speed(0)
    time.sleep(0.3)

    # Back up in the opposite direction
    reverse_heading = (current_heading + 180) % 360
    droid.roll(reverse_heading, BACKUP_SPEED, BACKUP_DURATION)

    # Pick a new random heading
    offset = random.randint(HEADING_CHANGE_MIN, HEADING_CHANGE_MAX)
    new_heading = (current_heading + offset) % 360

    # Resume patrol color
    droid.set_main_led(COLOR_PATROL)
    print(f"  New heading: {new_heading}°")

    return new_heading


def main():
    print("BB-8 Patrol Mode")
    print("=" * 40)
    print("BB-8 will drive autonomously and avoid obstacles.")
    print("Press Ctrl+C to stop.")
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

            heading = 0
            droid.set_main_led(COLOR_PATROL)
            print("Patrolling...")

            try:
                while True:
                    droid.set_heading(heading)
                    droid.set_speed(PATROL_SPEED)

                    if detect_collision(droid):
                        heading = handle_collision(droid, heading)

                    time.sleep(POLL_INTERVAL)

            except KeyboardInterrupt:
                print("\nStopping patrol...")
                droid.stop_roll()
                droid.set_main_led(COLOR_IDLE)

    except KeyboardInterrupt:
        print("\nInterrupted.")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

    print("Patrol ended. BB-8 is going to sleep.")


if __name__ == "__main__":
    main()
