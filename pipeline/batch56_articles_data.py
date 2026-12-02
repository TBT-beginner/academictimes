# -*- coding: utf-8 -*-
"""Batch 56 Unified Loader (2026-12-02)"""

from data_batch56_part1 import SENIOR_PART1
from data_batch56_part2 import SENIOR_PART2
from data_batch56_junior_part1 import JUNIOR_PART1
from data_batch56_junior_part2 import JUNIOR_PART2

BATCH56_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH56_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH56_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH56_SENIOR)}"
assert len(BATCH56_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH56_JUNIOR)}"
assert [a['slug'] for a in BATCH56_SENIOR] == [a['slug'] for a in BATCH56_JUNIOR], "Slug mismatch!"
