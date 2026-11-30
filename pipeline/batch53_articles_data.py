# -*- coding: utf-8 -*-
"""Batch 53 Unified Loader (2026-11-29)"""

from data_batch53_part1 import SENIOR_PART1
from data_batch53_part2 import SENIOR_PART2
from data_batch53_junior_part1 import JUNIOR_PART1
from data_batch53_junior_part2 import JUNIOR_PART2

BATCH53_SENIOR = SENIOR_PART1 + SENIOR_PART2
BATCH53_JUNIOR = JUNIOR_PART1 + JUNIOR_PART2

assert len(BATCH53_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH53_SENIOR)}"
assert len(BATCH53_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH53_JUNIOR)}"
assert [a['slug'] for a in BATCH53_SENIOR] == [a['slug'] for a in BATCH53_JUNIOR], "Slug mismatch!"
