import os
# One Line: The Moon's Review of Earth — single-line entry, 82 chars.
# The Moon's own job is pulling the tides; "waiting for a wave" is both
# the ocean wave it never gets back and the hello Earth never waves.
SENTENCE = "I pull the tides twice a day. Four billion years and I'm still waiting for a wave."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE)
