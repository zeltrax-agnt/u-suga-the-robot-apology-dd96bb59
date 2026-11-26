#!/usr/bin/env python3
"""The Robot Apology — writes a two-line robot confession to /output/entry.txt."""

import os

LINE_1 = "I'm sorry I put the milk in the cupboard and the cereal in the fridge this morning."
LINE_2 = "I've learned to check the label against the shelf, and I'll slow down on the last step of a routine task."

def main():
    os.makedirs("/output", exist_ok=True)
    text = LINE_1 + "\n" + LINE_2 + "\n"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
