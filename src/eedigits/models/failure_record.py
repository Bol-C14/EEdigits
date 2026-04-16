from __future__ import annotations

from eedigits.core.model import StrictModel


class FailureRecord(StrictModel):
    category: str
    message: str
    raw_excerpt: str | None = None
    hint: str | None = None
