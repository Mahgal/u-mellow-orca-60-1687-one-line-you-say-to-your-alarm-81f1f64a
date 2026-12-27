"""One Line You Say to Your Alarm Clock.

The entry is a single spoken bargain, written to the
output file exactly as it would be muttered half asleep.

Design notes, kept with the code so the choice of words
stays auditable:

* The opening is the universal negotiation. Nobody wakes
  up composing speeches; everybody asks for five minutes.
* The payment promised in exchange is wildly out of
  proportion: not just getting up, but becoming a new
  sort of person before breakfast.
* The examples of that new person are deliberately small
  and domestic -- a made bed, a glass of water -- because
  grand resolutions would not be funny at dawn.
* The closing promise is the twist. Swearing never to
  lie to the alarm clock again is itself the oldest lie
  in the bedroom, and the clock knows it.
* Three beats in one breath: bargain, transformation,
  confession. Nothing is explained, because the reader
  has already lived the scene.

The program is deterministic. Running it writes the one
line; running it with --selftest audits the line against
the gate (one clean line, 1 to 160 characters, UTF-8)
and against the three beats above.
"""

import os
import sys

# The line itself, split across source lines only for
# readability; the joined value is a single line.
TEXT = (
    "Five more minutes and I'll become the kind of person "
    "who makes the bed, drinks water, and never lies to an "
    "alarm clock again."
)

# Hard gate from the brief.
LIMIT = 160


def output_path():
    """Where the entry file belongs.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch
    directory; otherwise the conventional /output is used.
    """
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    """Return a list of problems with the candidate line.

    An empty list means the line passes both the formal
    gate and the editorial beats described at the top.
    """
    problems = []

    if not 1 <= len(text) <= LIMIT:
        problems.append(
            "length %d outside 1..%d" % (len(text), LIMIT)
        )

    if "\n" in text:
        problems.append("must be one line, found a newline")

    if text != text.strip():
        problems.append("must not start or end with space")

    if "  " in text:
        problems.append("must not contain double spaces")

    if "!" in text or "?" in text:
        problems.append("a mutter, not a shout: no ! or ?")

    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("must be valid UTF-8")

    beats = [
        ("the bargain", text.startswith("Five more minutes")),
        ("the small domestic proofs",
         "makes the bed, drinks water" in text),
        ("the lie inside the lie",
         "never lies to an alarm clock" in text),
        ("a clean full stop", text.endswith("again.")),
    ]
    for name, present in beats:
        if not present:
            problems.append("missing beat: " + name)

    return problems


def write_entry():
    """Write the line, with no trailing explanation."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


def selftest():
    """Audit the line and report its size against the gate."""
    problems = audit(TEXT)
    assert not problems, problems
    print("selftest ok (%d/%d chars)" % (len(TEXT), LIMIT))
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    return write_entry()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
