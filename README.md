# 2025 Shohei Ohtani Pitch Velocity Visualization

This project visualizes Shohei Ohtani's pitch velocity distribution for the 2025 season using a Ridgeline Plot (Joyplot).

## Visualization
![Ohtani Pitch Staircase](./ohtani_pitch_staircase_2025.png)

## Description
- **Data Source**: MLB Statcast (via `pybaseball`)
- **Pitch Types**: 4-Seam Fastball, Sweeper, Splitter, Sinker, Slider, Cutter, Curveball.
- **Key Feature**: The plot shows the distribution of release speeds for each pitch type, sorted by average velocity.

## Requirements
- pandas
- matplotlib
- joypy
- pybaseball