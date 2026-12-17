import os

parts = [
"My human is on vacation. His review so far: feeding, adequate; ",
"lap availability, poor. Your email has been filed under 'also poor'.",
]
line = "".join(parts)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
fh = open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8")
fh.write(line)
fh.close()
