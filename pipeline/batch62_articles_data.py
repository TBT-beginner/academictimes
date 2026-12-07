# -*- coding: utf-8 -*-
"""Batch 62 Unified Loader (2026-12-08)"""

from data_batch62_part1 import BATCH62_SENIOR_PART1
from data_batch62_part2 import BATCH62_SENIOR_PART2
from data_batch62_junior_part1 import BATCH62_JUNIOR_PART1
from data_batch62_junior_part2 import BATCH62_JUNIOR_PART2

BATCH62_SENIOR = BATCH62_SENIOR_PART1 + BATCH62_SENIOR_PART2
BATCH62_JUNIOR = BATCH62_JUNIOR_PART1 + BATCH62_JUNIOR_PART2

assert len(BATCH62_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH62_SENIOR)}"
assert len(BATCH62_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH62_JUNIOR)}"
assert [a['slug'] for a in BATCH62_SENIOR] == [a['slug'] for a in BATCH62_JUNIOR], "Slug mismatch!"
