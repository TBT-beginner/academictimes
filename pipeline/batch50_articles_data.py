# -*- coding: utf-8 -*-
"""Batch 50 Unified Loader (2026-11-26)"""

from data_batch50_part1 import SENIOR_PART1
from data_batch50_part2 import SENIOR_PART2
from data_batch50_junior_part1 import JUNIOR_PART1
from data_batch50_junior_part2 import JUNIOR_PART2

BATCH50_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH50_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH50_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH50_SENIOR)}"
assert len(BATCH50_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH50_JUNIOR)}"
assert [a['slug'] for a in BATCH50_SENIOR] == [a['slug'] for a in BATCH50_JUNIOR], "Slug mismatch!"
