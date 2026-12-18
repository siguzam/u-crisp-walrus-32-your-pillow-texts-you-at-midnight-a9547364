import os

# A midnight text, timestamp first, period last.
line = (
    "12:00 a.m.: you've flipped me three times for the cool side "
    "tonight; at some point this stops being love."
)

assert line.endswith(".")
assert 1 <= len(line) <= 140, len(line)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
