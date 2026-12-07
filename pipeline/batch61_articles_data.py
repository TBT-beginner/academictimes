# -*- coding: utf-8 -*-
"""Batch 61 Unified Loader (2026-12-07)"""

from data_batch61_part1 import BATCH61_SENIOR_PART1
from data_batch61_part2 import BATCH61_SENIOR_PART2
from data_batch61_junior_part1 import BATCH61_JUNIOR_PART1
from data_batch61_junior_part2 import BATCH61_JUNIOR_PART2

BATCH61_SENIOR = BATCH61_SENIOR_PART1 + BATCH61_SENIOR_PART2
BATCH61_JUNIOR = BATCH61_JUNIOR_PART1 + BATCH61_JUNIOR_PART2

assert len(BATCH61_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH61_SENIOR)}"
assert len(BATCH61_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH61_JUNIOR)}"
assert [a['slug'] for a in BATCH61_SENIOR] == [a['slug'] for a in BATCH61_JUNIOR], "Slug mismatch!"
