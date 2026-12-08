"""The Office One-Liner Open — one joke about office life.

Writes the entry to the hardcoded path /output/entry.txt.
Gate: UTF-8 text, 1 to 280 characters, not only whitespace.
"""

import os

ENTRY = "Our coffee machine's been broken since March, so Dedi brings his French press in, charges us 15k a cup, and now earns more per hour than the manager who keeps promising to fix it."

assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, must be 1-280"
assert ENTRY.strip(), "entry must not be only whitespace"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
