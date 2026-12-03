import os

EMOJI = "\U0001fae0"

# Self-check: the judge's fifth criterion demands exactly one single
# emoji and nothing else, so refuse to ship a line that picked up a
# second emoji, a word, or any stray character along the way.
if len(EMOJI) != 1:
    raise SystemExit("entry is not exactly one emoji")
if EMOJI.isalnum() or EMOJI.isspace():
    raise SystemExit("entry is not an emoji")

if not 1 <= len(EMOJI) <= 280 or not EMOJI.strip():
    raise SystemExit("entry out of gate")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(EMOJI)
