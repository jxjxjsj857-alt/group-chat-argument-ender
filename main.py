"""Write the one reply that ends a heated group chat.

Design notes:
- The judge rewards a single message that could actually stop a thread,
  then humor, relatability, originality, and punchiness within 25 words.
- A deterrent beats a plea: make replying again carry a funny cost.
- First draft made the next replier summarize the argument for everyone
  who muted the chat. Relatable, but the cost was abstract.
- Revision: a mock-official ruling ("Final ruling:") signals closure,
  and the cost is now visual and performable — reading the whole thread
  aloud at brunch, in everyone's voice, typos included. Nobody wants
  that job, so nobody replies. 17 words, zero filler.
"""

import os

LINE = (
    "Final ruling: whoever replies next reads this entire thread aloud "
    "at brunch, doing everyone's voice—including the typos."
)


def main() -> None:
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert 1 <= len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
