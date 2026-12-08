#!/usr/bin/env python3
"""Draw a radar (spider) chart in the terminal. Stdlib only."""
import math, sys

def radar_chart(data, size=21, max_value=10.0):
    """data: list of (label, value 0..max_value). Returns an ASCII radar chart."""
    if len(data) < 3:
        return "Need at least 3 axes for a radar chart."
    centre = size // 2
    radius = centre - 1
    grid = [[" " for _ in range(size)] for _ in range(size)]
    points = []
    for i, (label, value) in enumerate(data):
        angle = 2 * math.pi * i / len(data) - math.pi / 2
        r = max(0.0, min(value / max_value, 1.0)) * radius
        x = centre + round(r * math.cos(angle))
        y = centre + round(r * math.sin(angle))
        points.append((x, y))
    def line(x0, y0, x1, y1):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = round(x0 + (x1 - x0) * s / steps)
            y = round(y0 + (y1 - y0) * s / steps)
            if 0 <= x < size and 0 <= y < size and grid[y][x] == " ":
                grid[y][x] = "·"
    # Axes spokes
    for i in range(len(data)):
        angle = 2 * math.pi * i / len(data) - math.pi / 2
        line(centre, centre, centre + round(radius * math.cos(angle)),
             centre + round(radius * math.sin(angle)))
    # Polygon connecting the data points
    for (x0, y0), (x1, y1) in zip(points, points[1:] + points[:1]):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = round(x0 + (x1 - x0) * s / steps)
            y = round(y0 + (y1 - y0) * s / steps)
            if 0 <= x < size and 0 <= y < size:
                grid[y][x] = "*"
    for x, y in points:
        grid[y][x] = "●"
    grid[centre][centre] = "+"
    lines = ["".join(row) for row in grid]
    lines.append("")
    lines += [f"  ● {label}: {value:g}/{max_value:g}" for label, value in data]
    return "\n".join(lines)

DEMO = [("Speed", 8), ("Power", 6), ("Skill", 9), ("Stamina", 7), ("Focus", 8)]

def main():
    if "--demo" in sys.argv:
        print("ASCII Radar Chart — Player Skills")
        print(radar_chart(DEMO))
        return
    print("ASCII Radar Chart")
    print("Enter data as label:value pairs (0-10) separated by commas. Need at least 3.")
    raw = input("Data: ").strip()
    if not raw:
        print(radar_chart(DEMO)); return
    data = []
    for part in raw.split(","):
        if ":" not in part:
            print(f"Skipping invalid entry: {part!r}"); continue
        label, val = part.rsplit(":", 1)
        try:
            data.append((label.strip(), float(val)))
        except ValueError:
            print(f"Skipping {part!r}: value is not a number")
    print(radar_chart(data))

if __name__ == "__main__":
    main()
