import os

ENTRY = (
    "The man from 9 pressed every button, then got out at 2, so I "
    "stopped between 6 and 7: we wait at each floor he chose, "
    "starting with this one, which isn't one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
