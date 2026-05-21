import pytest
from faker import Faker

from slack2md import blocks_to_markdown


@pytest.fixture
def invalid_blocks():
    return [
        [],
        [{}],
        [{"type": None}],
        [{"type": "rich_text"}],
        [{"type": "rich_text", "elements": None}],
        [{"type": "rich_text", "elements": []}],
        [{"type": "rich_text", "elements": [{"type": None}]}],
        [{"type": "rich_text", "elements": [{"type": "rich_text_section"}]}],
        [{"type": "rich_text", "elements": [{"type": "rich_text_section", "text": None}]}],
        [{"type": "rich_text", "elements": [{"type": "rich_text_section", "elements": None}]}],
        [{"type": "rich_text", "elements": [{"type": "rich_text_section", "elements": []}]}],
        [
            {
                "type": "rich_text",
                "elements": [{"type": "rich_text_section", "elements": [{"type": None}]}],
            }
        ],
        [
            {
                "type": "rich_text",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [
                            {"type": "text", "text": None},
                            {"type": "text", "text": "sample", "style": None},
                            {"type": "text", "text": "sample", "style": {"nope": None}},
                        ],
                    }
                ],
            }
        ],
    ]


# testdataset
fake = Faker()
sentence = fake.sentences(1)[0]
word = fake.words(1)[0]

valid_blocks = [
    (
        [
            {
                "type": "rich_text",
                "elements": [
                    {"type": "rich_text_section", "elements": [{"type": "text", "text": sentence}]}
                ],
            }
        ],
        sentence,
    ),
    (
        [
            {
                "type": "rich_text",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [
                            {"type": "text", "text": word, "style": {"bold": True}},
                            {"type": "text", "text": word, "style": {"italic": True}},
                        ],
                    }
                ],
            }
        ],
        f"**{word}***{word}*",
    ),
]


def test_rich_text_plain_text_section():
    fake = Faker()
    sentences = fake.sentences()

    for sentence in sentences:
        blocks = [
            {
                "type": "rich_text",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [{"type": "text", "text": sentence}],
                    }
                ],
            }
        ]

        assert blocks_to_markdown(blocks) == sentence


def test_blocks_to_markdown_invalid_inputs(invalid_blocks):
    assert blocks_to_markdown(invalid_blocks) == ""


@pytest.mark.parametrize("value, expected", valid_blocks)
def test_blocks_to_markdown_valid_inputs(value, expected):
    assert blocks_to_markdown(value) == expected
