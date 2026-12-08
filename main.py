import os


ENTRY_LINE = "SOL's 24h low: $57.86 — $61.08 rejection caps the bounce, stops under the $58.58 intraday low get swept into the Dec 6-7 support shelf before buyers reload."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_LINE + "\n")


if __name__ == "__main__":
    main()
