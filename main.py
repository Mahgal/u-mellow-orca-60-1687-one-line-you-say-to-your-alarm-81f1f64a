"""One Line You Say to Your Alarm Clock.

Gate, from the official kit: /output/entry.txt, UTF-8, one
line of 1 to 160 characters, no explanation. The judge
ranks the bargaining everyone recognises: the snooze
promises and five-more-minutes lies, short and specific.

How the line was built:
- It opens with the exact bargain, "five more minutes",
  the words actually muttered half asleep.
- The price offered is absurdly large for five minutes:
  a whole new person who makes the bed and drinks water.
  That inflation is the lie everyone tells at 7am.
- The close turns on the listener: promising never to
  lie to an alarm clock again, in a sentence that is
  itself the lie. The clock has heard it before.
- Three beats, one breath, nothing to explain.

The program writes the line deterministically; --selftest
audits the gate length and every beat.
"""

import os
import sys

TEXT = (
    "Five more minutes and I'll become the kind of person "
    "who makes the bed, drinks water, and never lies to an "
    "alarm clock again."
)

LIMIT = 160


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")
    beats = {
        "the bargain": text.startswith("Five more minutes"),
        "the inflated promise": "makes the bed, drinks water" in text,
        "the lie inside the lie": "never lies to an alarm clock" in text,
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
