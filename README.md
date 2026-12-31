# Eduard Lych

**Advanced Control · Model Predictive Control · State Estimation**

I’m an MSc student in Electrical Engineering at the Technical University of Denmark (DTU), specialising in Automation and Robot Technology. I expect to graduate in June 2028. I design feedback controllers in MATLAB and Simulink, implement them on mobile robots in C++ and use Python to compare simulations with measurements.

Looking for a part-time role in control engineering in **Greater Copenhagen, 15–20 hours per week**.

[**CV in English (PDF, 2 pages)**](./Eduard-Lych-CV.pdf) · [Contact me through a public GitHub issue](https://github.com/eduardlych/eduardlych/issues/new) · Please leave personal details out of issues.

## Software I maintain

**[Wind turbine control](https://github.com/eduardlych/wind-turbine-control)** · I turned my BSc work into a Python experiment for students without MATLAB. You can compare your own PI gains with two reference designs and export the results as CSV or JSON. I test the Python implementation against the original Simulink results and [document where they differ](https://github.com/eduardlych/wind-turbine-control/blob/main/EXPERIMENTS.md#where-the-simulations-differ). The Python code and tests are MIT licensed.

**[WorldProtect](https://github.com/eduardlych/WorldProtect-Hytale)** · [Download on CurseForge](https://www.curseforge.com/hytale/mods/worldprotect) · [LGPL-3.0-or-later](https://github.com/eduardlych/WorldProtect-Hytale/blob/main/NOTICE.md)

I develop this Hytale server plugin under the name **Elych**. Server owners use it to manage land claims and permissions. CurseForge recorded **2,900+ downloads** by December 2026. For [version 1.21.3](https://www.curseforge.com/hytale/mods/worldprotect/files/10630588), I worked on permission changes during active interactions, backup recovery and automated regression tests across four server versions.

## Selected projects

| Project | What I tested | What changed |
| --- | --- | --- |
| [5 MW wind turbine](https://github.com/eduardlych/wind-turbine-control) · Individual BSc thesis | I simulated two fixed PI tunings on a flexible-tower model using the [same 40 wind profiles](https://github.com/eduardlych/wind-turbine-control/blob/main/results/wind-sweep.csv). | Compared with the numerically tuned PI, the frequency-domain design reduced RMS rotor speed error by **63.5%** and increased pitch travel by **26.0%** (median paired changes). Peak tower displacement increased in 39 of 40 pairs. |
| Four coupled tanks · DTU 02619, team project | We simulated linear MPC with and without pump flow limits, solving the constrained quadratic program in Python. | For a **10%** step in the level setpoint, pump saturation increased the tracking error. |
| [Luna 44](https://github.com/eduardlych/luna-mobile-robot) · Embedded control | I implemented wheel-speed and turn-rate PI control in C++ on a Teensy 4.1 and compared two cornering strategies. | Rolling turns took **9.20 s** versus **10.79 s** with stops in one [floor trial per strategy](https://github.com/eduardlych/luna-mobile-robot/blob/main/analysis/floor_tests.csv). Peak deviation from the marking increased by **1.2 mm** in odometry. [Watch the turn](https://github.com/eduardlych/luna-mobile-robot#watch-the-first-corner) |
| [Keyboard robot](https://github.com/eduardlych/keyboard-robot-vision) · Team project | I calibrated the wrist camera and wrote the code that maps keys to joint angles. A fitted grid locates keys with obscured labels. | The estimated shift for H was **20.32 mm** for a measured **20 mm** move. Both photos also informed calibration. [Replay the photos](https://github.com/eduardlych/keyboard-robot-vision#run-the-demo) |

**Try a project without hardware.** Run `python3 benchmark.py steps` in the turbine repository or `make check` in Luna with Python 3 and a C++17 compiler. The [vision demo](https://github.com/eduardlych/keyboard-robot-vision#run-the-demo) also needs Tesseract and the listed Python packages.

## More work with teams

- [RegBot](https://github.com/eduardlych/regbot-control-systems) · We used cascaded feedback for balance and tested position control under load. The Python model shows how moving a lead filter changes overshoot.
- [STM32 regression test](./checks/space-adventures.sh) · I implemented the digital joystick input, menu navigation and asteroid respawn logic in our team project. The host test checks 32 input patterns and compares two versions of the respawn code.
- [Motor positioning](./projects/LabVIEW%20Motor%20Positioning/) · Our team used optical feedback and a PWM drive. The Python model illustrates the neutral command.
- [FPGA verification](https://github.com/eduardlych/fpga-digital-design/actions/workflows/ci.yml) · Our team built a six-lamp controller in VHDL. The verification checks 144 state and input combinations, including braking during a turn.
- [EcoCar lighting test](https://github.com/eduardlych/ecocar-electronics/blob/main/verify.cpp) · Our team built a rear-light prototype. The desktop test covers red outputs and the visible hazard timer in a firmware excerpt.

As a teaching assistant in Control Engineering 1 at DTU, I helped students tune controllers and interpret their test runs.

[![Illustration of the keyboard robot project](./robot-arm.svg)](https://github.com/eduardlych/keyboard-robot-vision)
