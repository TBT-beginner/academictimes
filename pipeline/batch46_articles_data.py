# -*- coding: utf-8 -*-
"""Batch 46 Unified Loader (2026-11-22)"""

from data_batch46_part1 import SENIOR_PART1
from data_batch46_part2 import SENIOR_PART2
from data_batch46_junior_part1 import JUNIOR_PART1
from data_batch46_junior_part2 import JUNIOR_PART2

BATCH46_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH46_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH46_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH46_SENIOR)}"
assert len(BATCH46_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH46_JUNIOR)}"
assert [a['slug'] for a in BATCH46_SENIOR] == [a['slug'] for a in BATCH46_JUNIOR], "Slug mismatch!"
