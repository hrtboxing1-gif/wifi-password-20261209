#!/usr/bin/env python3
"""make.fun entry: "Wi-Fi Password Punchline Sprint" (u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078).

Writes one-line joke about a Wi-Fi password to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt),
the file the program/v1 harness scores. Prints only the entry line itself.
Python 3, standard library only. No network.
"""

import os

ENTRY = 'I taped the Wi-Fi password under the router, so now the router is the only one in the house who knows it — and it refuses to tell.'

# The sealed gate refuses an entry that is empty or over the limit,
# so refuse to write one instead of shipping a bad file.
if not ENTRY.strip() or len(ENTRY) > 200:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 200")

# Second check: the entry must be exactly as the bounty asks, with no
# double spaces.
if "\n" in ENTRY:
    raise SystemExit("entry must be a single line")
if "  " in ENTRY:
    raise SystemExit("entry has a double space")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
