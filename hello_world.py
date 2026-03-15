"""
BB-8 Hello World - Basic BLE connection test.

Tests the full pipeline: BLE scan, connect, LED control, movement, and disconnect.
Make sure BB-8 is awake (place on charger or shake) before running.
"""

import sys
import time

from spherov2 import scanner
from spherov2.sphero_edu import SpheroEduAPI
from spherov2.types import Color


def main():
    print("Searching for BB-8... (make sure it's awake on the charger or shake it)")

    try:
        toy = scanner.find_toy(toy_name="BB-D3F9")
    except Exception as e:
        print(f"Could not find BB-8: {e}")
        print("Troubleshooting tips:")
        print("  - Place BB-8 on its charging dock or shake it to wake it up")
        print("  - Ensure Bluetooth is enabled and terminal has Bluetooth permission")
        print("  - Try using a BLE scanner (nRF Connect) to verify BB-8 is advertising")
        sys.exit(1)

    print("Found BB-8! Connecting...")

    try:
        with SpheroEduAPI(toy) as droid:
            print("Connected!")

            # Calibration: turn on back LED so user can align BB-8
            print("Calibration: align BB-8 so the blue tail light points at you...")
            droid.set_back_led(255)
            time.sleep(3)
            droid.set_back_led(0)
            print("Calibration complete.")

            # LED test: cycle through colors
            print("Testing LEDs...")
            for name, color in [
                ("Red", Color(r=255, g=0, b=0)),
                ("Green", Color(r=0, g=255, b=0)),
                ("Blue", Color(r=0, g=0, b=255)),
            ]:
                print(f"  {name}")
                droid.set_main_led(color)
                time.sleep(1)

            # Movement test: roll forward
            print("Rolling forward...")
            droid.roll(0, 60, 2)
            time.sleep(0.5)

            # Spin test
            print("Spinning 360 degrees...")
            droid.spin(360, 1)
            time.sleep(0.5)

            # Dome test (may not work on BB-8 hardware)
            try:
                print("Testing dome position...")
                droid.set_dome_position(45)
                time.sleep(1)
                droid.set_dome_position(0)
                time.sleep(0.5)
            except Exception:
                print("  Dome control not supported on this BB-8.")

            # Sensor test: read accelerometer
            accel = droid.get_acceleration()
            print(f"Accelerometer reading: x={accel['x']:.2f}, y={accel['y']:.2f}, z={accel['z']:.2f}")

            # Success indicator
            droid.set_main_led(Color(r=0, g=255, b=0))
            time.sleep(1)

            print("All tests passed!")

    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    except Exception as e:
        print(f"Error during connection: {e}")
        sys.exit(1)

    print("Done! BB-8 is going to sleep.")


if __name__ == "__main__":
    main()
