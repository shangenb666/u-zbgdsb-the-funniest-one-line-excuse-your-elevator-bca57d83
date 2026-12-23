"""Elevator excuse, 157 bytes / 157 chars (cap 160 characters).

First-person elevator with a specific grudge: Dana from 9B pressed every
button twice at 8:02, so it stopped between 4 and 5. The final clause is
an already-happened, timed result: by 8:03 she had confessed to the
security camera and named the 13th floor.
"""
import os

LINE = (
    "I stopped between 4 and 5 at 8:02 because Dana from 9B pressed "
    "every button twice; by 8:03 she had confessed to the security "
    "camera and named the 13th floor."
)


def main() -> None:
    # One line only: no title, no surrounding quotes, no explanation.
    os.makedirs("/output", exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join("/output", name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        try:
            os.chmod(path, 0o644)
        except PermissionError:
            pass
    print(LINE)


if __name__ == "__main__":
    assert len(LINE) == 157 and len(LINE.encode("utf-8")) == 157
    assert len(LINE) <= 160
    main()
