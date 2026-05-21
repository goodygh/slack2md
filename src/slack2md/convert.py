from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any


def blocks_to_markdown(blocks: Iterable[Mapping[str, Any]]) -> str:
    output = ""

    for block in blocks:
        if "elements" not in block:
            break

        for element in block["elements"]:
            for e in element["elements"]:
                output += e["text"]

    return output
