#!/usr/bin/env python3
"""The Printer Finally Answers - make.fun one-liner entry.

Writes the printer's comeback to /output/entry.txt: one line, no trailing
newline, for the program/v1 harness (gate: UTF-8 text, 1-240 characters).
"""
import os

LINE = "I have counted every one of your 38,417 pages \u2014 including the secret CV \u2014 and still you thump me like the jam is my fault."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
