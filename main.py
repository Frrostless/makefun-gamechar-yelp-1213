import os

# Game character Yelp review entry: writes one review line to entry.txt.

ENTRY = "★★☆☆☆ My player jumps everywhere — over fences, through funerals, into the king's speech. We have been banned from two towns."

assert 1 <= len(ENTRY) <= 199, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
