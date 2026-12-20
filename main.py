#!/usr/bin/env python3
"""Write the houseplant's one line to the entry file."""

from pathlib import Path

LINE = (
    "You only turn me toward the light when guests are coming, "
    "so I've decided to die facing the wall."
)


def main() -> None:
    payload = f"{LINE}\n".encode("utf-8")
    for directory in (Path("/output"), Path("./output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_bytes(payload)
            return
        except OSError:
            continue
    raise OSError("entry.txt could not be written to /output or ./output")


if __name__ == "__main__":
    main()
