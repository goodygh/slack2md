from slack2md import blocks_to_markdown


def test_rich_text_plain_text_section():
    blocks = [
        {
            "type": "rich_text",
            "elements": [
                {
                    "type": "rich_text_section",
                    "elements": [
                        {"type": "text", "text": "Hello"},
                        {"type": "text", "text": "\n"},
                        {"type": "text", "text": "World"},
                    ],
                }
            ],
        }
    ]

    assert blocks_to_markdown(blocks) == "Hello\nWorld"
