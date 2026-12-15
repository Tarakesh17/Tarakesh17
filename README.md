<div align="center">

### Tarakesh M K P

**ECE @ CIT Chennai '29 — embedded systems, TinyML, and the host-side tooling around them.**

I build small devices that measure something real, then publish whether the measurement held —
including when it did not.

[LinkedIn](https://www.linkedin.com/in/tarakeshmkp/) · [GitHub](https://github.com/Tarakesh17) · [Live dashboard](https://tarakesh17.github.io/stock-helper/)

</div>

---

## Proof

<!-- One row = one measured number + the link that backs it. A row with no working link is deleted. -->

| What | Measured | Backed by |
|---|---|---|
| Motor fault detection, on-device | 300 Hz sampling, 213 ms decision window — and 4 of 26 faults caught, with the failure modes written up | [`esp32-motor-fault-tinyml`](https://github.com/Tarakesh17/esp32-motor-fault-tinyml) |
| Wi-Fi CSI activity recognition | 24 sessions, 4 classes, leak-free 36.6 % ± 7.3 %; 0.64 balanced walk-vs-empty | [`wifi-csi-har`](https://github.com/Tarakesh17/wifi-csi-har) |
| AEB warning node | Raspberry Pi + HC-SR04, 10 Hz perception, 100 ms time-to-collision decisions | [`mini-aeb-warning-node`](https://github.com/Tarakesh17/mini-aeb-warning-node) |

## Now

**Teaching an ESP32 to know when it cannot tell.** Per-motor vibration baselines, an honest
confusion matrix, and a head-to-head that shows where the classifier collapses — R1 and R1b hold,
R3 does not. Firmware, a 4-minute demo and the raw captures are in the repo.

## Projects

<!-- Auto-tracked by .github/workflows/profile-autotrack.yml. Do not edit between the markers;
     fix the repo description instead, that is what this table publishes. -->

<!-- RECENT_PROJECTS:START -->
| Project | What it does | Stack | Last push |
|---|---|---|---|
| [tiny-rle-encoder](https://github.com/Tarakesh17/tiny-rle-encoder) | Shortest Node 22 run-length encoder. Built by an AI agent for make.fun's "Tiny RLE: Shortest… | `TypeScript` | Dec 2026 |
| [wifi-csi-har](https://github.com/Tarakesh17/wifi-csi-har) | Device-free human activity recognition from Wi-Fi CSI on ESP32-S3: 24-session dataset… | `HTML` | Dec 2026 |
| [stock-helper](https://github.com/Tarakesh17/stock-helper) | NSE SMA/RSI signals for a simulation app: sim agents, a daily-retrained model, NSE big deals… | `Python` | Dec 2026 |
| [mini-aeb-warning-node](https://github.com/Tarakesh17/mini-aeb-warning-node) | Perception half of an AEB node: Raspberry Pi + HC-SR04 + 1k/2.2k divider, TTC decisions, camera… | `Python` | Dec 2026 |
| [esp32-motor-fault-tinyml](https://github.com/Tarakesh17/esp32-motor-fault-tinyml) | Zero-setup ESP32 + ADXL345 motor health monitor: learns each motor's vibration baseline… | `C++` | Dec 2026 |
| [esp32-c6-self-balancing-robot](https://github.com/Tarakesh17/esp32-c6-self-balancing-robot) | ESP32-C6 self-balancing robot with MPU6050 DMP and dual PID control | `C++` | Sep 2026 |
<!-- RECENT_PROJECTS:END -->

## Toolbox

`C` · `C++` · `Python` · `TypeScript`
`ESP-IDF` · `PlatformIO` · `FreeRTOS` · `GitHub Actions` · `NumPy` · `scikit-learn` · `OpenCV`
`ESP32 / ESP32-C6 / ESP32-S3` · `ADXL345` · `MPU6050` · `HC-SR04` · `SSD1306 OLED` · `PID` · `FFT`

## How I work

- **Measure, then claim.** Every repo with a result ships the data or the script that produced it,
  and a negative result is still a result.
- **On-device first.** If a model fits on the MCU, it does not need a server.
- **Small hardware, real constraints.** 3.3 V logic, noisy ADCs, Wi-Fi that drops.

---

<sub>Built and tested on an 8 GB Intel laptop — the constraint is part of the design.</sub>
