# -*- coding: utf-8 -*-
"""Batch 59 Unified Loader (2026-12-05)"""

from data_batch59_part1 import BATCH59_SENIOR_PART1
from data_batch59_part2 import BATCH59_SENIOR_PART2
from data_batch59_junior_part1 import BATCH59_JUNIOR_PART1
from data_batch59_junior_part2 import BATCH59_JUNIOR_PART2

BATCH59_SENIOR = BATCH59_SENIOR_PART1 + BATCH59_SENIOR_PART2
BATCH59_JUNIOR = BATCH59_JUNIOR_PART1 + BATCH59_JUNIOR_PART2

assert len(BATCH59_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH59_SENIOR)}"
assert len(BATCH59_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH59_JUNIOR)}"
assert [a['slug'] for a in BATCH59_SENIOR] == [a['slug'] for a in BATCH59_JUNIOR], "Slug mismatch!"
