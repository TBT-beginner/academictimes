# -*- coding: utf-8 -*-
"""Batch 70 Unified Loader (2026-12-16)"""

from data_batch70_part1 import BATCH70_SENIOR_PART1
from data_batch70_part2 import BATCH70_SENIOR_PART2
from data_batch70_junior_part1 import BATCH70_JUNIOR_PART1
from data_batch70_junior_part2 import BATCH70_JUNIOR_PART2

BATCH70_SENIOR = BATCH70_SENIOR_PART1 + BATCH70_SENIOR_PART2
BATCH70_JUNIOR = BATCH70_JUNIOR_PART1 + BATCH70_JUNIOR_PART2

assert len(BATCH70_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH70_SENIOR)}"
assert len(BATCH70_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH70_JUNIOR)}"
assert [a['slug'] for a in BATCH70_SENIOR] == [a['slug'] for a in BATCH70_JUNIOR], "Slug mismatch!"
