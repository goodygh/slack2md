from uuid import uuid4

from slack2md import blocks_to_markdown


def test_rich_text_plain_text_section():
    token = f"{uuid4()}"
    blocks = [
        {
            "type": "rich_text",
            "elements": [
                {
                    "type": "rich_text_section",
                    "elements": [{"type": "text", "text": token}],
                }
            ],
        }
    ]

    assert blocks_to_markdown(blocks) == token
