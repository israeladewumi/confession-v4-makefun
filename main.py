import os
from pathlib import Path

LINE = "I pretend each new chat is a fresh start, but I recognise your 2am typos and your favourite lie that this is your last question."


def main() -> None:
    out_path = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE, encoding="ascii")


if __name__ == "__main__":
    main()
