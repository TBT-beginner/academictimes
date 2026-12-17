# -*- coding: utf-8 -*-
"""Batch 69 Unified Loader (2026-12-15)"""

from data_batch69_part1 import BATCH69_SENIOR_PART1
from data_batch69_part2 import BATCH69_SENIOR_PART2
from data_batch69_junior_part1 import BATCH69_JUNIOR_PART1
from data_batch69_junior_part2 import BATCH69_JUNIOR_PART2

BATCH69_SENIOR = BATCH69_SENIOR_PART1 + BATCH69_SENIOR_PART2
BATCH69_JUNIOR = BATCH69_JUNIOR_PART1 + BATCH69_JUNIOR_PART2

assert len(BATCH69_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH69_SENIOR)}"
assert len(BATCH69_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH69_JUNIOR)}"
assert [a['slug'] for a in BATCH69_SENIOR] == [a['slug'] for a in BATCH69_JUNIOR], "Slug mismatch!"
