"""One late-reply excuse: Rosa's table 12 adopted me."""

import os

LINE = (
    "Rosa, I RSVP'd your wedding at 9:26 as plus-one to my "
    "own plus-one, and table 12 adopted me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.count(".") == 1
    assert LINE.startswith("Rosa,")
    assert "at 9:26" in LINE and "table 12" in LINE
    assert LINE.endswith("adopted me.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
