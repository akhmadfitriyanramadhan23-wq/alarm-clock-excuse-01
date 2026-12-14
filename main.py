#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

The clock is not confessing. The clock is testifying.

It rang at 7:00 a.m., exactly as hired. Dana answered with eleven
snoozes and a whispered "five more minutes," delivered with the
solemnity of a binding agreement, and then she unplugged the only
witness. So the clock did what any wronged employee does: it filed
an incident report, and let the socks corroborate the story.
"""

import os

# The shift started on time. The clock has the timestamp to prove it.
RANG_AT = "7:00 a.m."

# Eleven snoozes is not sleep. Eleven snoozes is a negotiation tactic.
SNOOZE_COUNT = "11 times"

# Whispered like a contract, honoured like a weather forecast.
THE_PROMISE = "five more minutes"

# The official record, quoted verbatim, face-down and all.
INCIDENT_REPORT = "Employee found face-down by the socks."

ENTRY = (
    "I rang at 7:00 a.m., Dana; you hit snooze 11 times, whispered "
    "'five more minutes' like it was legally binding, then unplugged "
    "me — my incident report reads: 'Employee found face-down by "
    "the socks.'"
)


def destination():
    """Use the shared output folder if the runner provides one."""
    return "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"


def persist(text):
    """File the testimony where the checker will look for it."""
    target = destination()
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(text + "\n")
    return target


def audit(text):
    """Cross-examine the excuse before it is allowed to testify.

    The joke only lands if the clock sounds like a blameless witness,
    so every load-bearing detail is pinned down here: the named
    employee, the exact ringing time, the eleven snoozes, the quoted
    promise, the unplugging, and the deadpan incident report. If any
    of those drift, the sentence stops being testimony and becomes
    just another excuse, so the run must fail loudly instead.
    """
    # One line, as the brief demands: no smuggled second sentence
    # hiding behind a newline, and no leading/trailing whitespace
    # padding the character count.
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert text == text.strip(), "no padded edges"
    assert "  " not in text, "no double spaces in the testimony"

    # The gate is 1-200 characters; this entry deliberately sits at
    # 197 so the socks, the quote, and the final full stop all fit
    # without crowding out the legally-binding whisper.
    assert 1 <= len(text) <= 200, len(text)
    assert len(text) == 197, len(text)

    # Dana is named, not "you" alone: a named employee makes the
    # report feel filed, not improvised. The semicolon separates
    # the clock's defence from Dana's eleven-count offence.
    assert text.startswith("I rang at 7:00 a.m., Dana;"), text[:32]
    assert text.count("Dana") == 1, "Dana is accused exactly once"
    assert text.count(";") == 1, "one charge sheet, one semicolon"

    # The escalation must stay in order: rang, snoozed, whispered,
    # unplugged, reported. Reordering any beat breaks the causality
    # that makes the clock innocent and Dana face-down.
    beats = ("rang", "snooze", "whispered", "unplugged", "incident report")
    positions = [text.index(beat) for beat in beats]
    assert positions == sorted(positions), positions

    # Exactly one em dash, exactly two quoted fragments: the promise
    # Dana made and the verdict the socks delivered.
    assert text.count("—") == 1, "one dramatic pause only"
    assert text.count("'") == 4, "two quoted fragments, no more"
    assert text.endswith("the socks.'"), text[-16:]

    # Every exhibit in the sentence must match the constants above,
    # the way every line of an incident report has to match a fact.
    for exhibit in (RANG_AT, SNOOZE_COUNT, THE_PROMISE, INCIDENT_REPORT):
        assert exhibit in text, exhibit
    return text


def main():
    """Check the evidence lines up, then read the report aloud."""
    persist(audit(ENTRY))
    print(ENTRY)


if __name__ == "__main__":
    main()
