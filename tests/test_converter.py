import pytest
from faker import Faker

from slack2md import blocks_to_markdown

invalid_blocks = [
    [],
    ["string"],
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
            "elements": [{"type": "rich_text_section", "elements": [{"type": "text"}]}],
        }
    ],
    [
        {
            "type": "rich_text",
            "elements": [
                {"type": "rich_text_section", "elements": [{"type": "text", "style": None}]}
            ],
        }
    ],
    [
        {
            "type": "rich_text",
            "elements": [
                {"type": "rich_text_section", "elements": [{"type": "text", "style": "bold"}]}
            ],
        }
    ],
    [
        {
            "type": "rich_text",
            "elements": [
                {
                    "type": "rich_text_section",
                    "elements": [{"type": "text", "style": "bold", "text": None}],
                }
            ],
        }
    ],
    [
        {
            "type": "rich_text",
            "elements": [{"type": "rich_text_section", "elements": [{"type": "link"}]}],
        }
    ],
    [
        {
            "type": "rich_text",
            "elements": [
                {"type": "rich_text_section", "elements": [{"type": "link", "text": "word"}]}
            ],
        }
    ],
    [
        {
            "type": "rich_text_section",
            "elements": [{"type": "emoji", "name": "slightly_smiling_face"}],
        }
    ],
    [
        {
            "type": "rich_text_section",
            "elements": [{"type": "emoji", "unicode": "1f44d-1f3fxd"}],
        }
    ],
]


def test_text_with_empty_style_dict_is_treated_as_plain_text():
    blocks = [
        {
            "type": "rich_text",
            "elements": [
                {
                    "type": "rich_text_section",
                    "elements": [{"type": "text", "text": "sample", "style": {}}],
                }
            ],
        }
    ]

    assert blocks_to_markdown(blocks) == "sample"


# testdataset
fake = Faker()
sentence = fake.sentences(1)[0]
word = fake.words(1)[0]
uri = fake.uri()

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
                            {"type": "text", "text": None},
                            {"type": "text", "text": "sample", "style": None},
                            {"type": "text", "text": "sample", "style": {"nope": None}},
                        ],
                    }
                ],
            }
        ],
        "samplesample",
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
                            {"type": "text", "text": word, "style": {"strike": True}},
                            {"type": "text", "text": word, "style": {"underline": True}},
                            {"type": "text", "text": word, "style": {"code": True}},
                            {"type": "link", "url": uri, "text": word},
                        ],
                    }
                ],
            }
        ],
        f"**{word}***{word}*~~{word}~~<u>{word}</u>`{word}`[{word}]({uri})",
    ),
    (
        [
            {
                "type": "rich_text",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [
                            {
                                "type": "text",
                                "text": word,
                                "style": {
                                    "strike": True,
                                    "underline": True,
                                    "italic": True,
                                    "bold": False,
                                },
                            }
                        ],
                    }
                ],
            }
        ],
        f"*<u>~~{word}~~</u>*",
    ),
    (
        [
            {
                "type": "rich_text_list",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [{"type": "text", "text": f"{word} 1"}],
                    }
                ],
                "style": "bullet",
                "indent": 0,
                "border": 0,
            },
            {
                "type": "rich_text_list",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [{"type": "text", "text": f"{word} 1.1"}],
                    }
                ],
                "style": "bullet",
                "indent": 1,
                "border": 0,
            },
        ],
        (f"* {word} 1\n  * {word} 1.1\n"),
    ),
    (
        [
            {
                "type": "rich_text_list",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [{"type": "text", "text": f"{word} 1"}],
                    }
                ],
                "style": "ordered",
                "indent": 0,
                "border": 0,
            },
            {
                "type": "rich_text_list",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [{"type": "text", "text": f"{word} 1.1"}],
                    }
                ],
                "style": "ordered",
                "indent": 1,
                "border": 0,
            },
        ],
        (f"1. {word} 1\n  1. {word} 1.1\n"),
    ),
    (
        [
            {
                "type": "rich_text_list",
                "elements": [
                    {
                        "type": "rich_text_section",
                        "elements": [{"type": "text", "text": f"{word} 1"}],
                    }
                ],
                "style": "ordered",
                "indent": 0,
                "offset": 3,
                "border": 0,
            },
        ],
        (f"4. {word} 1\n"),
    ),
    (
        [{"type": "rich_text_quote", "elements": [{"type": "text", "text": word}]}],
        (f"> {word}\n"),
    ),
    (
        [
            {
                "type": "rich_text_preformatted",
                "elements": [{"type": "text", "text": word}],
                "border": 0,
            }
        ],
        (f"```\n{word}\n```"),
    ),
    (
        [
            {
                "type": "rich_text_section",
                "elements": [
                    {"type": "emoji", "name": "slightly_smiling_face", "unicode": "1f642"}
                ],
            }
        ],
        ("🙂"),
    ),
    (
        [
            {
                "type": "rich_text_section",
                "elements": [
                    {"type": "emoji", "name": "+1::skin-tone-4", "unicode": "1f44d-1f3fd"}
                ],
            }
        ],
        ("👍🏽"),
    ),
    (
        [
            {
                "type": "unknown",
                "elements": [{"type": "text", "text": "unknown"}],
            }
        ],
        ("unknown"),
    ),
    (
        [
            {
                "type": "unknown",
                "name": "unknown",
            }
        ],
        ("unsupported type: unknown"),
    ),
    (
        [
            {
                "type": "rich_text_section",
                "elements": [{"type": "link", "url": "https://example.com"}],
            }
        ],
        ("https://example.com"),
    ),
    (
        [
            {
                "type": "rich_text_section",
                "elements": [{"type": "user", "user_id": "U123456"}],
            }
        ],
        ("@U123456"),
    ),
    (
        [
            {
                "type": "rich_text_section",
                "elements": [{"type": "broadcast", "range": "range"}],
            }
        ],
        ("@range"),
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


@pytest.mark.parametrize("invalid_block", invalid_blocks)
def test_blocks_to_markdown_invalid_inputs(invalid_block):
    assert blocks_to_markdown(invalid_block) == ""


@pytest.mark.parametrize("value, expected", valid_blocks)
def test_blocks_to_markdown_valid_inputs(value, expected):
    assert blocks_to_markdown(value) == expected
