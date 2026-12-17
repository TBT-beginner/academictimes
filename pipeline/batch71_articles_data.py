# -*- coding: utf-8 -*-
"""Batch 71 Unified Loader (2026-12-17)"""

from data_batch71_part1 import BATCH71_SENIOR_PART1
from data_batch71_part2 import BATCH71_SENIOR_PART2
from data_batch71_junior_part1 import BATCH71_JUNIOR_PART1
from data_batch71_junior_part2 import BATCH71_JUNIOR_PART2

BATCH71_SENIOR = BATCH71_SENIOR_PART1 + BATCH71_SENIOR_PART2
BATCH71_JUNIOR = BATCH71_JUNIOR_PART1 + BATCH71_JUNIOR_PART2

assert len(BATCH71_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH71_SENIOR)}"
assert len(BATCH71_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH71_JUNIOR)}"
assert [a['slug'] for a in BATCH71_SENIOR] == [a['slug'] for a in BATCH71_JUNIOR], "Slug mismatch!"
