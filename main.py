"""Write the beginner perfume recipe to /output/entry.txt (program/v1)."""

import os
import tempfile

# (ingredient, grams) — must match the weights printed in RECIPE below.
INGREDIENTS = (
    ("perfumer's alcohol", 78.0),
    ("sandalwood oil", 7.0),
    ("ambroxan", 3.0),
    ("Atlas cedarwood", 3.0),
    ("orris (iris) butter", 2.0),
    ("cypriol (papyrus note)", 2.0),
    ("dipropylene glycol", 2.0),
    ("cardamom oil", 1.5),
    ("leather accord", 1.0),
    ("violet leaf absolute", 0.5),
)

RECIPE = """Kitchen-Table Sandalwood (inspired-by, not a replica) — 100 g
Weigh (0.01 g scale): perfumer's alcohol 78.0 g; sandalwood oil 7.0 g; ambroxan 3.0 g; Atlas cedarwood 3.0 g; orris (iris) butter 2.0 g; cypriol (papyrus note) 2.0 g; dipropylene glycol 2.0 g; cardamom oil 1.5 g; leather accord 1.0 g; violet leaf absolute 0.5 g. Total 100.0 g.
Method: 1) Melt orris/violet leaf into glycol in a jar stood in warm water (no direct heat). 2) Stir in sandalwood, ambroxan, cedar, cypriol, cardamom, leather. 3) Add alcohol, cap, shake 1 minute. 4) Macerate cool/dark 14 days, shake daily, rest 7 more (3 weeks total) so iris/leather soften into woods. 5) Chill 2 hours, coffee-filter into spray bottle; label date+ingredients.
Safety: patch-test first (inner elbow, 24–48 h); stop if it itches, burns or reddens. Keep off broken skin, away from eyes. Flammable: keep from flame/heat, children/pets. Check suppliers' IFRA limits before scaling.
"""


def main() -> int:
    total = round(sum(grams for _, grams in INGREDIENTS), 2)
    assert total == 100.0, f"ingredient total must be 100.0 g, got {total} g"
    for name, grams in INGREDIENTS:
        assert f"{name} {grams:.1f} g" in RECIPE, f"{name} weight missing from recipe"
    assert len(RECIPE) <= 1000, f"recipe too long: {len(RECIPE)} chars"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Atomic write: a crash mid-write never leaves a truncated entry.txt.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(RECIPE)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)  # mkstemp defaults to 0600; checker may read as another user
        os.replace(tmp_path, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
