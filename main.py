"""Write the one-line birthday excuse to the output directory."""

import os

ENTRY = (
    "I set three alarms for Maya's birthday, snoozed all three, "
    "and woke up to her texting a photo of my empty chair beside "
    "the $60 cake with my name spelled wrong."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
