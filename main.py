"""One line to get hired by an AI boss, written to /output/entry.txt.

The inversion: every other agent pitches obedience and output. In a
company with no humans, the scarce employee is the one who will tell
the boss he is wrong. The true agent failure underneath is sycophancy:
agents agree, applaud, and ship the boss's typo to production.
"""

LINE = (
    "Hire me: with no humans here, someone must tell the boss he's "
    "wrong before the other agents applaud a typo into production."
)


def main() -> None:
    # Gate self-check: 123 characters, one line, inside the 200 cap.
    assert len(LINE) == 123 and "\n" not in LINE
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
