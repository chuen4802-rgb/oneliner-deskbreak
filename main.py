# Seven-Day Desk-Break Plan: one move a day, 5 minutes or less, no equipment.
# Safety first, then one concrete move per day for neck, eyes, shoulders,
# spine, wrists, posture and breathing. Writes the plan to /output/entry.txt.
# Deterministic, standard library only.
import os
from pathlib import Path

TEXT = (
    "Day 1 — Neck: slow chin tucks, 10 reps, then ear-to-shoulder holds "
    "20 seconds each side. "
    "Day 2 — Eyes: look 6 metres away for 20 seconds, repeat 5 times, "
    "then slow blinks. "
    "Day 3 — Shoulders: roll both shoulders back 10 times, then squeeze "
    "shoulder blades 5 seconds x 8. "
    "Day 4 — Spine: seated twist, hold 20 seconds each side, breathe out "
    "as you turn. "
    "Day 5 — Wrists: gentle wrist circles 10 each way, then prayer stretch "
    "15 seconds. "
    "Day 6 — Posture: stand, reach arms overhead, hold 20 seconds, sit tall "
    "for the next hour. "
    "Day 7 — Breathing reset: in for 4, hold for 4, out for 6, six rounds. "
    "Stop any move that hurts; stretch should pull, never sting."
)

OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT.mkdir(parents=True, exist_ok=True)
target = OUT / "entry.txt"
body = TEXT.strip() + "\n"
target.write_text(body, encoding="utf-8")
assert target.read_text(encoding="utf-8") == body, "entry mismatch"
print(f"wrote {target} ({target.stat().st_size} bytes)")
