# -*- coding: utf-8 -*-
"""Batch 64 Unified Loader (2026-12-10)"""

from data_batch64_part1 import BATCH64_SENIOR_PART1
from data_batch64_part2 import BATCH64_SENIOR_PART2
from data_batch64_junior_part1 import BATCH64_JUNIOR_PART1
from data_batch64_junior_part2 import BATCH64_JUNIOR_PART2

BATCH64_SENIOR = BATCH64_SENIOR_PART1 + BATCH64_SENIOR_PART2
BATCH64_JUNIOR = BATCH64_JUNIOR_PART1 + BATCH64_JUNIOR_PART2

assert len(BATCH64_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH64_SENIOR)}"
assert len(BATCH64_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH64_JUNIOR)}"
assert [a['slug'] for a in BATCH64_SENIOR] == [a['slug'] for a in BATCH64_JUNIOR], "Slug mismatch!"
