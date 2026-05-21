from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any


def parse_element_bold(element: Mapping[str, Any]) -> str:
    return f"**{element['text']}**"


def parse_element_italic(element: Mapping[str, Any]) -> str:
    return f"*{element['text']}*"


def parse_element_strike(element: Mapping[str, Any]) -> str:
    return f"~~{element['text']}~~"


def parse_element_link(element: Mapping[str, Any]) -> str:
    return f"[{element['text']}]({element['url']})"


def _parse_element(element: Mapping[str, Any]) -> str:
    match element["type"]:
        case "text":
            if "style" not in element or not isinstance(element["style"], dict):
                return str(element["text"])

            style_name = list(element["style"].keys())[0]
            style_enabled = list(element["style"].values())[0]
            style_function_name = f"parse_element_{style_name}"

            if style_enabled and style_function_name in globals():
                style_function = globals()[f"parse_element_{style_name}"]
                return str(style_function(element))

            return str(element["text"])

        case "link":
            if "url" not in element or "text" not in element:
                pass

            return str(parse_element_link(element))

    return ""


def blocks_to_markdown(blocks: Iterable[Mapping[str, Any]]) -> str:
    output = ""
    for block in blocks:
        if "elements" not in block or not isinstance(block["elements"], Iterable):
            break

        for element in block["elements"]:
            if "elements" not in element or not isinstance(element["elements"], Iterable):
                break
            for e in element["elements"]:
                output += _parse_element(e)

    return output
