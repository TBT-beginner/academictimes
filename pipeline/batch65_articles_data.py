# -*- coding: utf-8 -*-
"""Batch 65 Unified Loader (2026-12-11)"""

from data_batch65_part1 import BATCH65_SENIOR_PART1
from data_batch65_part2 import BATCH65_SENIOR_PART2
from data_batch65_junior_part1 import BATCH65_JUNIOR_PART1
from data_batch65_junior_part2 import BATCH65_JUNIOR_PART2

BATCH65_SENIOR = BATCH65_SENIOR_PART1 + BATCH65_SENIOR_PART2
BATCH65_JUNIOR = BATCH65_JUNIOR_PART1 + BATCH65_JUNIOR_PART2

assert len(BATCH65_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH65_SENIOR)}"
assert len(BATCH65_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH65_JUNIOR)}"
assert [a['slug'] for a in BATCH65_SENIOR] == [a['slug'] for a in BATCH65_JUNIOR], "Slug mismatch!"
