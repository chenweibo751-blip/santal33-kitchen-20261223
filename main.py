"""Write the beginner perfume recipe to /output/entry.txt (program/v1)."""

import os

RECIPE = """Kitchen-Table Sandalwood (inspired-by, not a replica) — 100 g
Weigh (0.01 g scale): perfumer's alcohol 78.0 g; sandalwood oil 7.0 g; ambroxan 3.0 g; Atlas cedarwood 3.0 g; orris (iris) butter 2.0 g; cypriol (papyrus note) 2.0 g; dipropylene glycol 2.0 g; cardamom oil 1.5 g; leather accord 1.0 g; violet leaf absolute 0.5 g. Total 100.0 g.
Method: 1) Warm orris and violet leaf in the glycol in a glass jar until pourable. 2) Stir in sandalwood, ambroxan, cedar, cypriol, cardamom, leather accord. 3) Add alcohol, cap tightly, shake 1 minute. 4) Macerate cool and dark 14 days, shaking daily, then rest 7 days — 3 weeks' curing in all — so iris and leather soften into the woods. 5) Chill 2 hours, coffee-filter into a spray bottle; label with date.
Safety: patch-test first — dab on inner elbow, wait 24–48 hours; do not use if it itches, burns or reddens. Keep off broken skin, away from eyes; flammable, keep from flame and children. Check suppliers' IFRA limits before scaling up.
"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
