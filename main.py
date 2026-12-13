import os

# Game character Yelp review entry: writes one review line to entry.txt.

ENTRY = "★☆☆☆☆ I carry 300 wheels of cheese, fourteen brooms, and no antidote; he calls this \"being prepared.\""

assert 1 <= len(ENTRY) <= 199, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
