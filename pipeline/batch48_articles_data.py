# -*- coding: utf-8 -*-
"""Batch 48 Unified Loader (2026-11-24)"""

from data_batch48_part1 import SENIOR_PART1
from data_batch48_part2 import SENIOR_PART2
from data_batch48_junior_part1 import JUNIOR_PART1
from data_batch48_junior_part2 import JUNIOR_PART2

BATCH48_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH48_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH48_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH48_SENIOR)}"
assert len(BATCH48_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH48_JUNIOR)}"
assert [a['slug'] for a in BATCH48_SENIOR] == [a['slug'] for a in BATCH48_JUNIOR], "Slug mismatch!"
