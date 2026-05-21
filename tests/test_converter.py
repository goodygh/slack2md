from faker import Faker

from slack2md import blocks_to_markdown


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
