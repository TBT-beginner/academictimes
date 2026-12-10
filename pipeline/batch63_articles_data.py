# -*- coding: utf-8 -*-
"""Batch 63 Unified Loader (2026-12-09)"""

from data_batch63_part1 import BATCH63_SENIOR_PART1
from data_batch63_part2 import BATCH63_SENIOR_PART2
from data_batch63_junior_part1 import BATCH63_JUNIOR_PART1
from data_batch63_junior_part2 import BATCH63_JUNIOR_PART2

BATCH63_SENIOR = BATCH63_SENIOR_PART1 + BATCH63_SENIOR_PART2
BATCH63_JUNIOR = BATCH63_JUNIOR_PART1 + BATCH63_JUNIOR_PART2

assert len(BATCH63_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH63_SENIOR)}"
assert len(BATCH63_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH63_JUNIOR)}"
assert [a['slug'] for a in BATCH63_SENIOR] == [a['slug'] for a in BATCH63_JUNIOR], "Slug mismatch!"
