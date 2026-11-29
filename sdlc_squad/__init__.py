"""sdlc-squad — a file distribution: locate the kit, print the load order.

No network, no telemetry. The package puts the Markdown kit on disk, tells you where
it landed, and can assemble one skill's session load for a single paste.
"""

__version__ = "0.1.3"

from pathlib import Path

KIT = Path(__file__).parent / "kit"

# The one definition of a session's load order (docs/0.1.3-plans E7). The CLI, the
# bundle builder (scripts/build-bundles.sh), and AGENTS.md all follow it;
# tests/cli/test_load_order.py fails if they drift.
LOAD_ORDER = [
    "shared/system-conventions.md",
    "shared/glossary-and-org.md",
    "roles/<role>.md",
    "skills/<role>/<skill>/SKILL.md",
    "shared/output-schemas/<schema>.md",
]

# Step 5 is the schema the skill declares in its frontmatter
# (`metadata.output-schema`); a skill that declares `none` loads four files.
SCHEMA_STEP = LOAD_ORDER[4]
