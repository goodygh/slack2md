from __future__ import annotations

from collections.abc import Mapping
from typing import Any


def _parse_style_bold(text: str) -> str:
    return f"**{text}**"


def _parse_style_italic(text: str) -> str:
    return f"*{text}*"


def _parse_style_strike(text: str) -> str:
    return f"~~{text}~~"


def _parse_style_underline(text: str) -> str:
    return f"<u>{text}</u>"


def _parse_style_code(text: str) -> str:
    return f"`{text}`"


STYLE_PARSER = {
    "bold": _parse_style_bold,
    "italic": _parse_style_italic,
    "strike": _parse_style_strike,
    "underline": _parse_style_underline,
    "code": _parse_style_code,
}


def _parse_element_link(element: Mapping[str, Any]) -> list[str]:
    if "url" not in element:
        return []

    if "text" not in element:
        return [f"{element['url']}"]
    else:
        return [f"[{element['text']}]({element['url']})"]


def _parse_styles(element: Mapping[str, Any]) -> list[str]:
    result = element["text"]

    for style_name, enabled in element["style"].items():
        if enabled and style_name in STYLE_PARSER:
            result = str(STYLE_PARSER[style_name](result))

    return [result]


def _parse_text(element: Mapping[str, Any]) -> list[str]:
    if "text" not in element or not isinstance(element["text"], str):
        return []

    if (
        "style" in element
        and isinstance(element["style"], dict)
        and len(element["style"].keys()) > 0
    ):
        return _parse_styles(element)

    return [str(element["text"])]


def _parse_text_list(element: Mapping[str, Any]) -> list[str]:
    offset = element.get("offset", 0) + 1
    indentation = "  " * element.get("indent", 0)
    style = element.get("style", "bullet")

    parsed = _parse_elements(element)

    if style == "ordered":
        return [f"{indentation}{i + offset}. {e}\n" for i, e in enumerate(parsed)]
    else:
        return [f"{indentation}* {e}\n" for e in parsed]


def _parse_element_quote(element: Mapping[str, Any]) -> list[str]:
    parsed = _parse_elements(element)
    return [f"> {e}\n" for e in parsed]


def _parse_element_preformatted(element: Mapping[str, Any]) -> list[str]:
    parsed = "\n".join(_parse_elements(element))
    return [f"```\n{parsed}\n```"]


def _parse_element_emoji(element: Mapping[str, Any]) -> list[str]:
    unicode_value = element.get("unicode")
    if not isinstance(unicode_value, str) or not unicode_value:
        return []

    try:
        parts = unicode_value.split("-")
        return ["".join(chr(int(part, 16)) for part in parts)]
    except ValueError:
        return []


def _parse_element_user(element: Mapping[str, Any]) -> list[str]:
    if "user_id" not in element:
        return []
    else:
        return [f"@{element['user_id']}"]


def _parse_element_broadcast(element: Mapping[str, Any]) -> list[str]:
    if "range" not in element:
        return []
    else:
        return [f"@{element['range']}"]


def _parse_elements(element: Mapping[str, Any]) -> list[str]:
    result: list[str] = []
    elements = element.get("elements", False)

    if isinstance(elements, list):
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
    "emoji": _parse_element_emoji,
    "user": _parse_element_user,
    "broadcast": _parse_element_broadcast,
}


def _parse_types(elements: Mapping[str, Any]) -> list[str]:
    if isinstance(elements, dict):
        element_type = elements.get("type", False)
        if element_type:
            if element_type in TYPE_PARSER:
                return TYPE_PARSER[element_type](elements)
            elif isinstance(elements.get("elements"), list):
                return TYPE_PARSER["rich_text"](elements)
            else:
                return [f"unsupported type: {element_type}"]

    return []


def blocks_to_markdown(blocks: list[Mapping[str, Any]]) -> str:
    output: list[str] = [""]

    if isinstance(blocks, list):
        for block in blocks:
            output = output + _parse_types(block)

    return "".join(output)
