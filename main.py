"""Write one toddler negotiation line for the make.fun competition."""

import os

LINE = (
    "I'm not going bed yet, I'm three and three-quarters "
    "— that's a grown-up, just with little socks."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
