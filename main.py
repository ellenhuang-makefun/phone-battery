import os
ENTRY = (
"At 3%: you charged your earbuds to 100 first; they get to hear me die in stereo."
)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(ENTRY)
print(ENTRY)
