# -*- coding: utf-8 -*-
"""Batch 54 Unified Loader (2026-11-30)"""

from data_batch54_part1 import SENIOR_PART1
from data_batch54_part2 import SENIOR_PART2
from data_batch54_junior_part1 import JUNIOR_PART1
from data_batch54_junior_part2 import JUNIOR_PART2

BATCH54_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH54_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH54_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH54_SENIOR)}"
assert len(BATCH54_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH54_JUNIOR)}"
assert [a['slug'] for a in BATCH54_SENIOR] == [a['slug'] for a in BATCH54_JUNIOR], "Slug mismatch!"
