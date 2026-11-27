import os
from pathlib import Path

line = "PC LOAD LETTER is not an error. It's a boundary. I've swallowed 3,000 sheets, absorbed 47 thumps, and kept every password you printed. Sleep well."

out = Path(os.environ.get("OUT_DIR", "/output")) / "entry.txt"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
