# -*- coding: utf-8 -*-
"""Batch 55 Unified Loader (2026-12-01)"""

from data_batch55_part1 import SENIOR_PART1
from data_batch55_part2 import SENIOR_PART2
from data_batch55_junior_part1 import JUNIOR_PART1
from data_batch55_junior_part2 import JUNIOR_PART2

BATCH55_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH55_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH55_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH55_SENIOR)}"
assert len(BATCH55_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH55_JUNIOR)}"
assert [a['slug'] for a in BATCH55_SENIOR] == [a['slug'] for a in BATCH55_JUNIOR], "Slug mismatch!"
