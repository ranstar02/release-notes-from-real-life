"""Release Notes From Real Life — make.fun entry.

Writes one brutally honest changelog line about an everyday habit
to /output/entry.txt (OUTPUT_DIR env override for local testing).
No network, no randomness, no external dependencies.
"""

import os

ENTRY = (
    "v1.7.2: email flagged 'reply later' is now 214 days old. "
    "It has outlived the project it was about."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 chars"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
