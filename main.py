#!/usr/bin/env python3
"""make.fun entry: "Wi-Fi Password Punchline Sprint"
(slug u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078).

A one-line joke about a Wi-Fi password. The program writes the joke to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), the file the
program/v1 harness scores, and prints only the joke line itself.
Python 3, standard library only. No network.
"""

import os

ENTRY = 'I taped the Wi-Fi password under the router, so now the router is the only one in the house who knows it — and it refuses to tell.'

# The sealed gate refuses an entry that is empty or over 140 characters,
# so refuse to write one instead of shipping a bad file.
# Verified by python len(): this joke is 130 characters, one line.
if not ENTRY.strip() or len(ENTRY) > 140:
    raise SystemExit(f"entry is {len(ENTRY)} chars; limit is 140")

# The bounty wants one single-line joke, so check the shape:
# a single line, no double spaces.
if "\n" in ENTRY:
    raise SystemExit("entry must be a single line")
if "  " in ENTRY:
    raise SystemExit("entry has a double space")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY)
