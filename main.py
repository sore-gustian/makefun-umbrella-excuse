"""The Revolving Door Did It: the umbrella's own excuse."""

import os

ENTRY = (
    "I survived 100 drizzles and three bus-stop arguments, but at 6:42 "
    "this morning you opened me inside a revolving door, so the storm "
    "merely signed the paperwork."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
