import os

TEXT = (
    "1. Off the heat, set the pot in cold water 2 minutes; never stir or scrape.\n"
    "2. Spoon pale rice into a wide bowl, stopping a finger above the brown layer; leave the buffer.\n"
    "3. Spread thin, uncovered, 3 minutes so smoky steam escapes, then fold; grains stay separate.\n"
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
