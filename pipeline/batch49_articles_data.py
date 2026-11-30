# -*- coding: utf-8 -*-
"""Batch 49 Unified Loader (2026-11-25)"""

from data_batch49_part1 import SENIOR_PART1
from data_batch49_part2 import SENIOR_PART2
from data_batch49_junior_part1 import JUNIOR_PART1
from data_batch49_junior_part2 import JUNIOR_PART2

BATCH49_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH49_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH49_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH49_SENIOR)}"
assert len(BATCH49_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH49_JUNIOR)}"
assert [a['slug'] for a in BATCH49_SENIOR] == [a['slug'] for a in BATCH49_JUNIOR], "Slug mismatch!"
