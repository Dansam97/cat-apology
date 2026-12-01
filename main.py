import os

ENTRY = "I'm sorry your coffee soaked the keyboard, but it was the warmest spot in the house and I had already claimed it with my tail, so the mug was the one trespassing."

# Gate guard: the sealed scorer requires UTF-8 text of 1-200 characters,
# not only white space, and the judge brief requires exactly one sentence.
assert ENTRY.strip(), "entry must not be only white space"
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
