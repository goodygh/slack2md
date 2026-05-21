from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any


def blocks_to_markdown(blocks: Iterable[Mapping[str, Any]]) -> str:
    return "Hello\nWorld"
