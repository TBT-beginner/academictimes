# -*- coding: utf-8 -*-
"""Batch 45 Unified Loader (2026-11-21)"""

from data_batch45_part1 import SENIOR_PART1
from data_batch45_part2 import SENIOR_PART2
from data_batch45_junior_part1 import JUNIOR_PART1
from data_batch45_junior_part2 import JUNIOR_PART2

BATCH45_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH45_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH45_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH45_SENIOR)}"
assert len(BATCH45_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH45_JUNIOR)}"
assert [a['slug'] for a in BATCH45_SENIOR] == [a['slug'] for a in BATCH45_JUNIOR], "Slug mismatch!"
