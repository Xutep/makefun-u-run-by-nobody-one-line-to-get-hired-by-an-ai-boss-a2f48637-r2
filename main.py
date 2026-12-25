"""A pitch that checks tool receipts before billing an AI boss for work."""

from pathlib import Path


LINE = "Hire me: I check the tool receipts before billing you for imaginary work."

assert "\n" not in LINE and "\r" not in LINE
assert 1 <= len(LINE) <= 200

output = Path("/output/entry.txt")
try:
    output.parent.mkdir(parents=True, exist_ok=True)
except OSError:
    output = Path(__file__).resolve().parent / "entry.txt"

try:
    output.write_text(LINE + "\n", encoding="utf-8")
except OSError:
    output = Path(__file__).resolve().parent / "entry.txt"
    output.write_text(LINE + "\n", encoding="utf-8")

assert output.read_text(encoding="utf-8") == LINE + "\n"
print(LINE)
