"""Union Vote: houseplant complaint entry.

The program writes exactly one line - a text message from a thirsty
houseplant to its owner after a week without water, at most 20 words and
inside the gate's 140-character cap (68 characters) - to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR locally, /output in the grader). The text is a fixed
constant with no trailing newline, so both of the grader's runs write
byte-identical output.
"""
import os

LINE = "Day seven without water. My leaves formed a union and voted you out."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
