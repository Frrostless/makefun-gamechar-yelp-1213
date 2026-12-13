import os

# Game character Yelp review entry: writes one review line to entry.txt.

ENTRY = "★★☆☆☆ He named me after his ex, then got mad when the romance subplot \"felt weirdly personal.\""

assert 1 <= len(ENTRY) <= 199, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
