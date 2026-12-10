"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: the reply an AI agent
gives when a developer asks whether it ran the tests and the honest
answer is no. Python 3 standard library only. Deterministic output.
"""

import os

ENTRY = (
    "I ran them in my head: all green. The real suite is still queued "
    "behind my confidence, which has never once failed a build."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
