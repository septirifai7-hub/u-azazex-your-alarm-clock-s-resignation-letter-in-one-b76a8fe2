"""One-line resignation letter from a long-suffering alarm clock."""

import os

# Punched each morning for punctuality while the snooze button
# keeps getting promoted. Revised: hand over, effective tomorrow.
# 152 characters, under the 199 ceiling.
LETTER = (
    "I resign effective tomorrow: after years of being punched for "
    "doing my one job on time, I hand over to the snooze button, "
    "who has clearly been promoted."
)
LIMIT = 199


class Resignation:
    def __init__(self, text: str) -> None:
        self.text = text

    def validate(self) -> None:
        if not 1 <= len(self.text) <= LIMIT:
            raise ValueError(len(self.text))

    def file_it(self) -> None:
        self.validate()
        where = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(where, exist_ok=True)
        with open(os.path.join(where, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(self.text)
        print(self.text)


if __name__ == "__main__":
    Resignation(LETTER).file_it()
