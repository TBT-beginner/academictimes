# -*- coding: utf-8 -*-
"""Batch 58 Unified Loader (2026-12-04)"""

from data_batch58_part1 import SENIOR_PART1
from data_batch58_part2 import SENIOR_PART2
from data_batch58_junior_part1 import JUNIOR_PART1
from data_batch58_junior_part2 import JUNIOR_PART2

BATCH58_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH58_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH58_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH58_SENIOR)}"
assert len(BATCH58_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH58_JUNIOR)}"
assert [a['slug'] for a in BATCH58_SENIOR] == [a['slug'] for a in BATCH58_JUNIOR], "Slug mismatch!"
