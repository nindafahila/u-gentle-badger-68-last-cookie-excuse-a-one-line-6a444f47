# Last Cookie Excuse: one line of comedy, written to entry.txt.
import os

LINE = (
    "The last cookie whispered 'save me from your brother,' so I hid "
    "it in the safest place I know: my stomach."
)


def main():
    # The grader reads entry.txt from the output directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


main()
