"""An invented tiny holiday for today, name plus celebration."""

import os

ENTRY = (
    "Happy Almost Day: toast the reply you nearly sent and nap you nearly "
    "took\u2014then finish one tiny thing and brag about it."
)


def main() -> None:
    assert len(ENTRY) <= 140, f"over the 140-character limit: {len(ENTRY)}"
    assert "\n" not in ENTRY

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
