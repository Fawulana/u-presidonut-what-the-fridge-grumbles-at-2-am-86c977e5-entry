"""What the Fridge Grumbles at 2 AM.

Writes one deterministic, offline, stdlib-only line: the fridge,
shushed for humming in its own kitchen, finally talks back.
"""

LINE = (
    "You shush my hum again at 2 AM like I'm the one eating your "
    "roommate's ham in my underwear. I'm the fridge. I live here."
)


def main() -> None:
    assert 1 <= len(LINE) <= 139
    assert "\n" not in LINE and "\r" not in LINE
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
