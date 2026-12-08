# ASCII Radar Chart

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/) [![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE) [![Terminal](https://img.shields.io/badge/Terminal-CLI-black.svg)]()

Draw a radar (spider) chart in the terminal — compare several skills or stats on one polygonal chart.

## Features

- ASCII radar/spider chart with spokes for each axis
- Polygon connecting all data points
- Works with any 3+ labelled values (0–10 scale)
- Built-in `--demo` mode with sample data

## How to Run

```bash
python3 ascii_radar_chart.py
```

Run the built-in demo (no input needed):

```bash
python3 ascii_radar_chart.py --demo
```

Requires Python 3.8+ and only the standard library — no extra packages to install.

## Example Output

```
          ●
       ·  *  ·
    ●····*····●
       *  +  *
          ●

  ● Speed: 8/10
  ● Power: 6/10
  ● Skill: 9/10
  ● Stamina: 7/10
  ● Focus: 8/10
```

## Author

**Shabd Vyas** — Junior AI Engineer
