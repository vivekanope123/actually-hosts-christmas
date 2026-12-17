"""The reply that ends a group-chat argument by taxing it.

Nobody wins the point; instead the next 'actually' carries a real
household penalty, so the thread chooses snacks and silence.
"""

import os

PENALTY = "hosts Christmas in matching pyjamas"
TRIGGER = "actually"

REPLY = (
    "Motion carried: we're pausing this until someone brings snacks; "
    "the next person to type 'actually' hosts Christmas in matching pyjamas."
)


def main():
    assert TRIGGER in REPLY and PENALTY in REPLY
    assert len(REPLY.split()) <= 25, len(REPLY.split())
    assert len(REPLY) <= 280
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REPLY + "\n")
    print(len(REPLY.split()), "words;", len(REPLY), "characters")
    print(REPLY)


if __name__ == "__main__":
    main()
