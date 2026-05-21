from __future__ import annotations

from collections.abc import Iterable, Mapping
from typing import Any


def _parse_style_bold(element: Mapping[str, Any]) -> str:
    return f"**{element['text']}**"


def _parse_style_italic(element: Mapping[str, Any]) -> str:
    return f"*{element['text']}*"


def _parse_style_strike(element: Mapping[str, Any]) -> str:
    return f"~~{element['text']}~~"


def _parse_style_underline(element: Mapping[str, Any]) -> str:
    return f"<u>{element['text']}</u>"


def _parse_style_code(element: Mapping[str, Any]) -> str:
    return f"`{element['text']}`"


def _parse_element_link(element: Mapping[str, Any]) -> list[str]:
    if "url" not in element or "text" not in element:
        return []

    return [f"[{element['text']}]({element['url']})"]


def _parse_text(element: Mapping[str, Any]) -> list[str]:
    if "text" not in element or not isinstance(element["text"], str):
        return []

    if (
        "style" not in element
        or not isinstance(element["style"], dict)
        or len(element["style"].keys()) == 0
    ):
        return [str(element["text"])]

    style_name = list(element["style"].keys())[0]
    style_enabled = list(element["style"].values())[0]
    style_function_name = f"_parse_style_{style_name}"

    if style_enabled and style_function_name in globals():
        style_function = globals()[f"_parse_style_{style_name}"]
        return [str(style_function(element))]

    return [str(element["text"])]


def _parse_text_list(element: Mapping[str, Any]) -> list[str]:
    indentation = "  " * element.get("indent", 0)
    style = element.get("style", "bullet")

    parsed = _parse_elements(element)

    if style == "ordered":
        return [f"{indentation}{i + 1}. {e}\n" for i, e in enumerate(parsed)]
    else:
        return [f"{indentation}* {e}\n" for e in parsed]


def _parse_element_quote(element: Mapping[str, Any]) -> list[str]:
    parsed = _parse_elements(element)
    return [f"> {e}\n" for e in parsed]


def _parse_element_preformatted(element: Mapping[str, Any]) -> list[str]:
    parsed = "\n".join(_parse_elements(element))
    return [f"```\n{parsed}\n```"]


def _parse_elements(element: Mapping[str, Any]) -> list[str]:
    result: list[str] = []
    elements = element.get("elements", False)

    if isinstance(elements, Iterable):
        for element in elements:
            result = result + _parse_types(element)

    return result


TYPE_PARSER = {
    "rich_text": _parse_elements,
    "rich_text_section": _parse_elements,
    "rich_text_list": _parse_text_list,
    "rich_text_quote": _parse_element_quote,
    "rich_text_preformatted": _parse_element_preformatted,
    "text": _parse_text,
    "link": _parse_element_link,
}


def _parse_types(elements: Mapping[str, Any]) -> list[str]:
    if isinstance(elements, dict):
        element_type = elements.get("type", False)
        if element_type and element_type in TYPE_PARSER:
            return TYPE_PARSER[element_type](elements)

    return []


def blocks_to_markdown(blocks: Iterable[Mapping[str, Any]]) -> str:
    output: list[str] = [""]

    if isinstance(blocks, list):
        for block in blocks:
            output = output + _parse_types(block)

    return "".join(output)
