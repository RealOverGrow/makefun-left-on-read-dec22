import os

LINE = (
    "Sorry, Maya, I read it at a red light, answered out loud to my "
    "dashboard, and spent four days annoyed you never responded, so I "
    "sent 'lol' to your follow-up."
)

# Gate: /output/entry.txt is UTF-8 text of 1 to 240 characters, not only
# white space.
assert LINE.isascii()
assert 1 <= len(LINE) <= 240
assert LINE.count(".") == 1 and LINE.endswith(".")

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
