#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to /output/entry.txt."""

LINE = "Four billion years hauling your tides, and my review is: you lit up, looked back, and still blamed the sea for everything."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
