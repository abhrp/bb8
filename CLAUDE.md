# Sphero BB-8 Python Controller Project

## 🎯 Project Overview
This project revitalizes a discontinued Sphero Star Wars BB-8 toy by bypassing the retired mobile apps and controlling it directly via Bluetooth Low Energy (BLE) using Python. The project uses the `spherov2` library to send commands and read sensor data (accelerometer, gyroscope, velocity) to enable manual control and autonomous behaviors.

## 🛠️ Environment & Dependencies
* **Python Version:** Python 3.7+
* **Core Library:** `spherov2.py` (Reverse-engineered Sphero Edu API)
* **Bluetooth Backend:** `bleak`
* **Keyboard Input:** `pynput` (for remote control script)
* **Installation Command:**
    ```bash
    pip install spherov2 bleak pynput
    ```

## 📂 Core Scripts & Capabilities

### 1. `hello_world.py` (Basic Connection)
* **Purpose:** Tests the BLE connection, verifies LED control, and executes basic movement.
* **Key Logic:** Uses `scanner.find_toy(toy_names=["BB-8"])` to locate the droid, sets main LED color, spins, and rolls briefly.

### 2. `remote_control.py` (Keyboard Driving)
* **Purpose:** Real-time remote control using keyboard inputs.
* **Controls:** * `Up Arrow`: Move forward (positive speed).
    * `Down Arrow`: Reverse (negative speed).
    * `Left/Right Arrows`: Adjust heading by ±30 degrees.
    * `Spacebar`: Emergency stop.
    * `ESC`: Quit and power down.
* **Key Logic:** Uses `pynput.keyboard.Listener` on a separate thread to handle key presses and adjust the `heading` and `speed` variables dynamically.

### 3. `patrol_mode.py` (Autonomous Driving)
* **Purpose:** BB-8 drives autonomously, detects walls/obstacles, and recalculates its route.
* **Key Logic:** * Polls the internal accelerometer using `droid.get_acceleration()`.
    * **Collision Threshold:** Checks if absolute X or Y acceleration exceeds `2.0` Gs. (Note: Adjust to `1.5` for soft carpets, or `3.0` for bumpy floors).
    * **Reaction:** Upon collision, the LED turns red, BB-8 backs up, picks a random new heading offset (90 to 270 degrees), and continues patrolling (LED turns blue).

## 🧠 Core Concepts & Sphero Mechanics

* **Heading System:** Sphero uses a 0° to 359° directional system. 0° is strictly defined by the internal IMU relative to the "Aim" or "Back LED".
* **Calibration (The Blue Tail Light):** To ensure 0° points away from the user, the blue "Back LED" must point directly at the user. Use `droid.set_back_led(255)` to assist with manual physical alignment before running scripts.
* **Dome Control:** The BB-8's head is magnetically attached and its rotation can be controlled independently using `droid.set_dome_position(angle)`.

## ⚠️ Troubleshooting & Hardware Quirks

1.  **The "Wake Up" Ritual:** BB-8 goes to deep sleep when inactive. To make it discoverable via BLE, place it on the charging dock or shake it physically before running a script.
2.  **Bluetooth Permissions:** On macOS and some Linux distributions, the terminal/IDE must explicitly be granted Bluetooth access in System Settings.
3.  **Battery Degradation:** These droids are older hardware. If BB-8 connects but instantly disconnects upon moving, the internal LiPo battery may have failed and cannot supply the necessary current to the motors.
4.  **MAC Address Fallback:** If `scanner.find_toy()` fails consistently, use a BLE scanner (like nRF Connect) to find the droid's MAC address and pass it directly to the connection logic.

## 🚀 Future Roadmap & Ideas
* [ ] Implement **Voice Alerts**: Play a sound on the computer when a collision occurs.
* [ ] Implement **Voice Control**: Use `SpeechRecognition` to command BB-8 verbally.
* [ ] Implement **Computer Vision**: Track BB-8 using a webcam and OpenCV to map a room or follow a colored object.
