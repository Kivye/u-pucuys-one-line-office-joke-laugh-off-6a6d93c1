#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — quitting triggers the offer.

Stdlib only, deterministic, no input/network/random.
Writes exactly one line to /output/entry.txt.

Line v1 (78 chars, verified): "I told my boss I was quitting and he
offered me the job I asked for last year."

Class gates verified offline: one sentence; zero digits (at most one
number allowed); punch at the final word ("year" — the offer only
arrives when quitting, so the timing is the joke); one concrete scene
(the resignation talk) + one specific human relation (my boss); no
list, no meta angle, no printer/Monday cliche, no rating suffix, and
nothing explains the punch.
"""
import os

TEXT = "I told my boss I was quitting and he offered me the job I asked for last year."


def build_entry() -> str:
    """Return the single-line entry text."""
    return TEXT


def _validate(text: str) -> None:
    """Gate self-checks (class gates, STRATEGY.md): one sentence, at most
    one number, punch at the final word, 1-200 chars, single line."""
    assert 1 <= len(text) <= 200, "gate: 1-200 chars"
    assert "\n" not in text and "\r" not in text, "gate: single line"
    assert text.count(".") == 1 and text.endswith("."), "gate: one sentence"
    assert sum(ch.isdigit() for ch in text) <= 1, "gate: at most one number"
    assert text.split()[-1] == "year.", "gate: punch at final word"
    assert text == text.strip(), "gate: no leading/trailing whitespace"
    assert "  " not in text, "gate: tight line, no double spaces"


def main() -> None:
    text = build_entry()
    _validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
