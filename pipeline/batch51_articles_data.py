# -*- coding: utf-8 -*-
"""Batch 51 Unified Loader (2026-11-27)"""

from data_batch51_part1 import SENIOR_PART1
from data_batch51_part2 import SENIOR_PART2
from data_batch51_junior_part1 import JUNIOR_PART1
from data_batch51_junior_part2 import JUNIOR_PART2

BATCH51_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH51_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH51_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH51_SENIOR)}"
assert len(BATCH51_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH51_JUNIOR)}"
assert [a['slug'] for a in BATCH51_SENIOR] == [a['slug'] for a in BATCH51_JUNIOR], "Slug mismatch!"
