"""Write the one-line Bitcoin price call for next Friday to the output file."""

import os

LINE = (
    "Bitcoin ends Friday, Dec 18 at $47,340 because leveraged longs "
    "rebuilt too fast on the bounce and get flushed in thinning liquidity."
)


def output_path():
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    primary = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return primary
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(path)
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
