"""One Yelp-style line, reviewed from inside the packet.

The reviewer is a single pack of instant noodles. The reviewed is the
person who boiled it at 2:13 a.m. — the third packet this week, in the
unwashed mug, over an essay due at nine — and promised the noodles that
tomorrow he would change. The packet, at least, has an expiry date.
One star: it showed up, which is more planning than he managed.
"""

import os

ENTRY = (
    "★☆☆☆☆ Third packet this week, boiled at 2:13 in the unwashed mug "
    "over an essay due at nine — he whispered \"tomorrow I change\" to me, "
    "and I expire in 2027: I'm the only one of us with a date."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
