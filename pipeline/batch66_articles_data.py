# -*- coding: utf-8 -*-
"""Batch 66 Unified Loader (2026-12-12)"""

from data_batch66_part1 import BATCH66_SENIOR_PART1
from data_batch66_part2 import BATCH66_SENIOR_PART2
from data_batch66_junior_part1 import BATCH66_JUNIOR_PART1
from data_batch66_junior_part2 import BATCH66_JUNIOR_PART2

BATCH66_SENIOR = BATCH66_SENIOR_PART1 + BATCH66_SENIOR_PART2
BATCH66_JUNIOR = BATCH66_JUNIOR_PART1 + BATCH66_JUNIOR_PART2

assert len(BATCH66_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH66_SENIOR)}"
assert len(BATCH66_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH66_JUNIOR)}"
assert [a['slug'] for a in BATCH66_SENIOR] == [a['slug'] for a in BATCH66_JUNIOR], "Slug mismatch!"
