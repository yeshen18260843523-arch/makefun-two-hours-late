"""The text you send your boss two hours after you were due in.

Rather than blaming traffic, the message treats the alarm clock as a
spouse who has walked out, which makes the apology memorable instead
of another grey 'sorry, overslept'.
"""

import os

WORD_CEILING = 25  # the brief says *under* twenty-five words

MESSAGE = (
    "So sorry — my alarm filed for divorce at 7, took the snooze "
    "button in the settlement, and I'm leaving now with coffee."
)


class LateText:
    """A tiny wrapper that counts words the way a reader would."""

    def __init__(self, body: str) -> None:
        self.body = body

    @property
    def word_count(self) -> int:
        return len(self.body.split())

    def check(self) -> str:
        if self.word_count >= WORD_CEILING:
            raise ValueError(
                f"{self.word_count} words; must stay under {WORD_CEILING}"
            )
        # Keep the arc intact: apology first, departure last. A late
        # text that ends on the joke instead of "leaving now" reads
        # like the sender is still in bed.
        if not self.body.startswith("So sorry"):
            raise ValueError("open with the apology")
        if "leaving now with coffee" not in self.body:
            raise ValueError("close by proving you are on your way")
        return self.body


def send() -> None:
    text = LateText(MESSAGE).check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    send()
