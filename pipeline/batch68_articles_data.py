# -*- coding: utf-8 -*-
"""Batch 68 Unified Loader (2026-12-14)"""

from data_batch68_part1 import BATCH68_SENIOR_PART1
from data_batch68_part2 import BATCH68_SENIOR_PART2
from data_batch68_junior_part1 import BATCH68_JUNIOR_PART1
from data_batch68_junior_part2 import BATCH68_JUNIOR_PART2

BATCH68_SENIOR = BATCH68_SENIOR_PART1 + BATCH68_SENIOR_PART2
BATCH68_JUNIOR = BATCH68_JUNIOR_PART1 + BATCH68_JUNIOR_PART2

assert len(BATCH68_SENIOR) == 12, f"Expected 12 Senior, got {len(BATCH68_SENIOR)}"
assert len(BATCH68_JUNIOR) == 12, f"Expected 12 Junior, got {len(BATCH68_JUNIOR)}"
assert [a['slug'] for a in BATCH68_SENIOR] == [a['slug'] for a in BATCH68_JUNIOR], "Slug mismatch!"
