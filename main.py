"""The Absurd Clause Contest — make.fun entry.

Writes one absurd clause, buried deep in a terms-of-service agreement,
to /output/entry.txt.
"""

LINE = (
    "In the event of an outage, users may scream into a pillow of "
    "their choosing, provided the pillow has been registered with "
    "the Company."
)


def verify_output() -> bool:
    """Read the written file back as bytes and confirm it matches."""
    with open("/output/entry.txt", "rb") as f:
        return f.read() == LINE.encode("utf-8")


def main() -> None:
    assert 1 <= len(LINE) <= 200, "clause must be 1-200 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    assert verify_output(), "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
