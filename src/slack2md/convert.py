from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any


def parse_bold(text: str) -> str:
    return f"**{text}**"


def parse_italic(text: str) -> str:
    return f"*{text}*"


def _parse_element(element: Mapping[str, Any]) -> str:
    match element["type"]:
        case "text":
            if "style" not in element:
                return str(element["text"])

            style_name = list(element["style"].keys())[0]
            style_enabled = list(element["style"].values())[0]
            style_function = globals()[f"parse_{style_name}"]

            if style_enabled:
                return str(style_function(element["text"]))

            return str(element["text"])

    return ""


def blocks_to_markdown(blocks: Iterable[Mapping[str, Any]]) -> str:
    output = ""
    for block in blocks:
        if "elements" not in block:
            break

        for element in block["elements"]:
            for e in element["elements"]:
                output += _parse_element(e)

    return output
