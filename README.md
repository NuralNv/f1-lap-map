# F1 Lap Map

Maps a Formula 1 qualifying lap using telemetry from FastF1. The track is
coloured by speed, with markers for braking zones and high-speed sections
(the fastest 20% of readings).

![Monza lap](monza_ver_qualifying.png)

## Install

    python -m pip install fastf1 matplotlib

## Run

Change the four variables at the top of f1_lap.py (year, circuit,
session_type, driver), then:

    python f1_lap.py

## How it works

- Loads one driver's fastest lap and its telemetry
- Plots the X/Y position as the circuit outline
- Colours each point by speed
- Marks points where the brake was on
- Marks points above the 80th percentile of speed

Built with Python, FastF1, pandas, and Matplotlib.
