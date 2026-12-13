import os

# Game character Yelp review entry: writes one review line to entry.txt.
# Final version (v6): NPC-witness cluster, selector prescreen pct~99.

ENTRY = "★☆☆☆☆ The blacksmith watched him sell my wedding ring for 40 gold, then whispered, 'Mate, that sword does 2 less damage.'"

assert 1 <= len(ENTRY) <= 199, len(ENTRY)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w") as f:
    f.write(ENTRY)
