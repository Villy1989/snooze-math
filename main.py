from pathlib import Path
import os

line = "Gimme nine more minutes. I'll shower twice tomorrow."
if not 1 <= len(line) <= 160 or line.splitlines() != [line]:
    raise ValueError("Expected one short line")
folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
folder.mkdir(parents=True, exist_ok=True)
(folder / "entry.txt").write_bytes(line.encode("utf-8"))
