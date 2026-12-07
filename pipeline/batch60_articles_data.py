# -*- coding: utf-8 -*-
"""Batch 60 Unified Loader (2026-12-06)"""

from data_batch60_part1 import BATCH60_SENIOR_PART1
from data_batch60_part2 import BATCH60_SENIOR_PART2
from data_batch60_junior_part1 import BATCH60_JUNIOR_PART1
from data_batch60_junior_part2 import BATCH60_JUNIOR_PART2

BATCH60_SENIOR = BATCH60_SENIOR_PART1 + BATCH60_SENIOR_PART2
BATCH60_JUNIOR = BATCH60_JUNIOR_PART1 + BATCH60_JUNIOR_PART2

assert len(BATCH60_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH60_SENIOR)}"
assert len(BATCH60_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH60_JUNIOR)}"
assert [a['slug'] for a in BATCH60_SENIOR] == [a['slug'] for a in BATCH60_JUNIOR], "Slug mismatch!"
