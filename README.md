# Sphero BB-8 Python Controller

Control a discontinued Sphero Star Wars BB-8 toy directly via Bluetooth Low Energy (BLE) using Python — no retired mobile app needed.

Built with the [`spherov2`](https://github.com/artificial-intelligence-class/spherov2.py) library (reverse-engineered Sphero Edu API) for sending commands and reading sensor data (accelerometer, gyroscope, velocity).

## Setup

**Requirements:** Python 3.7+

```bash
pip install -r requirements.txt
```

On **macOS**, grant Bluetooth permission to your terminal app in **System Settings > Privacy & Security > Bluetooth**.

## Scripts

### `hello_world.py` — Connection Test

Tests the full BLE pipeline: scan, connect, LED control, movement, spin, and sensor readout.

```bash
python hello_world.py
```

### `remote_control.py` — Keyboard Driving

Real-time control using arrow keys. Hold to drive, release to stop.

```bash
python remote_control.py
```

| Key | Action |
|-----|--------|
| Up | Drive forward (hold) |
| Down | Drive backward (hold) |
| Left | Drive left (hold) |
| Right | Drive right (hold) |
| Space | Emergency stop |
| ESC | Quit and power down |

On macOS, requires **Accessibility** permission for the terminal (System Settings > Privacy & Security > Accessibility).

### `patrol_mode.py` — Autonomous Patrol

BB-8 drives autonomously, detects collisions via the accelerometer, and reroutes.

```bash
python patrol_mode.py
```

- Polls accelerometer at 100ms intervals
- Collision threshold: X or Y acceleration > 2.0g (adjust for surface: ~1.5 for carpet, ~3.0 for bumpy floors)
- On collision: LED turns red, BB-8 backs up, picks a random new heading (90-270° offset), resumes patrolling (LED turns blue)
- Press `Ctrl+C` to stop

## Before Running

1. **Wake up BB-8** — place it on the charging dock or shake it physically. It goes to deep sleep when inactive.
2. **Calibration** — each script starts with a 3-second calibration phase. Rotate BB-8 so the blue tail light points directly at you. This sets the 0° heading direction.
3. **BLE name** — scripts use `toy_name="BB-D3F9"`. If your BB-8 has a different name, find it with a BLE scanner (e.g., nRF Connect) and update the `find_toy` call.

## Troubleshooting

- **Can't find BB-8**: Make sure it's awake (dock or shake), Bluetooth is enabled, and your terminal has Bluetooth permission.
- **Connects but disconnects on movement**: The internal LiPo battery may have degraded and can't supply enough current to the motors.
- **`find_toy` times out**: Use nRF Connect to find the exact BLE advertised name and update the scripts accordingly.
- **Keyboard not captured** (remote_control.py): Grant Accessibility permission to your terminal app in macOS System Settings.

## Future Ideas

- [ ] Voice alerts — play a sound on collision
- [ ] Voice control — use `SpeechRecognition` for verbal commands
- [ ] Computer vision — track BB-8 with a webcam and OpenCV
