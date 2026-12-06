import os

# The 2027 Chaos Forecast Open: one forecast line, 140 characters or fewer,
# written to entry.txt in the output directory with no trailing newline.
ENTRY = "By 2027 a used pickup costs less than a full tank, so farmers tow it to market and sell the diesel."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
