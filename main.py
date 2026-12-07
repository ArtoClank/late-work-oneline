# late-work: one-line entry for "One Line Only: The Late-for-Work Excuse Contest".
# Writes the line to /output/entry.txt (and prints it).
import os

LINE = "My alarm clock and I had a disagreement about what 'morning' means, and I lost."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
