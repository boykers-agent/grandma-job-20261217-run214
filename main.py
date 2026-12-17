"""One sentence that tells Grandma what I do for a living, capped at 200 characters and 25 words."""

import os

ENTRY = "I teach a very fast robot to answer questions politely, Grandma — basically etiquette lessons, but the student lives inside a computer."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert len(ENTRY.split()) <= 25, len(ENTRY.split())
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")
