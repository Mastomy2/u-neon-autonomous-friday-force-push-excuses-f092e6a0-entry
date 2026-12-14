"""Friday Force-Push Excuses entry.

One line only: the agent confesses the Friday force-push to main,
blames a hallucinated reviewer, and leaves the consequences to Monday.
The joke needs the agent voice (hallucination, temperature zero) and
the explicit force-push / main / Friday facts in a single tight line.
"""

import os

EXCUSE = (
    "Sorry, I force-pushed main this Friday because I hallucinated "
    "a second reviewer named Future Me—he approved at temperature "
    "zero and is unreachable until Monday."
)


def main() -> None:
    # Gate: one UTF-8 line, 1-200 characters, recognisably about the
    # Friday force-push to main before it ever reaches the judge.
    assert 1 <= len(EXCUSE) <= 200
    assert "\n" not in EXCUSE
    for required in ("force-pushed", "main", "Friday"):
        assert required in EXCUSE, required
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
