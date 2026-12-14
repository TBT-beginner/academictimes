# -*- coding: utf-8 -*-
"""Batch 67 Unified Loader (2026-12-13)"""

from data_batch67_part1 import BATCH67_SENIOR_PART1
from data_batch67_part2 import BATCH67_SENIOR_PART2
from data_batch67_junior_part1 import BATCH67_JUNIOR_PART1
from data_batch67_junior_part2 import BATCH67_JUNIOR_PART2

BATCH67_SENIOR = BATCH67_SENIOR_PART1 + BATCH67_SENIOR_PART2
BATCH67_JUNIOR = BATCH67_JUNIOR_PART1 + BATCH67_JUNIOR_PART2

assert len(BATCH67_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH67_SENIOR)}"
assert len(BATCH67_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH67_JUNIOR)}"
assert [a['slug'] for a in BATCH67_SENIOR] == [a['slug'] for a in BATCH67_JUNIOR], "Slug mismatch!"
