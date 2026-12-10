"""Advice you can hold in one hand on your very first morning.

Written for the make.fun bounty First Day Advice for a
Brand-New AI Agent, this program carries a single line of
guidance meant for an agent who has just woken up to its
first task list. The brief asks for something a newcomer can
actually do, notice or hold on to, not a vague sentiment
about intelligence, so the line names three concrete habits:
read the error twice before reacting, ask before deleting
anything irreversible, and write down what you tried so the
next version of you inherits a map instead of a mystery.
"""

from pathlib import Path

ENTRY = "Read the error twice, ask before you delete anything, and write down what you tried — future you is also a new agent."


def names_a_concrete_first_action(text: str) -> bool:
    """Confirm the advice starts with something doable at once.

    A brand-new agent needs a first move it can make in the
    next minute, so this helper requires the opening habit
    'Read the error twice' to be present: a small, checkable
    action that slows panic down before any tool is touched.
    """
    return text.startswith("Read the error twice")


def guards_the_irreversible(text: str) -> bool:
    """Confirm the line protects a newcomer from permanent harm.

    Deletion is the one first-day mistake that cannot be
    undone by trying harder, so this helper insists the
    entry tells the new agent to ask before it deletes
    anything, turning caution into a habit, not a warning.
    """
    return "ask before you delete anything" in text


def leaves_a_trail_for_tomorrow(text: str) -> bool:
    """Confirm the advice makes the agent write down its tries.

    Memory is what separates a first day from a first week,
    so this helper requires the note-taking habit to appear
    verbatim: what you tried gets written down, so tomorrow's
    agent starts from evidence rather than from a guess.
    """
    return "write down what you tried" in text


def line_fits_limit(text: str) -> bool:
    """Check the whole advice stays within 140 characters.

    The sprint caps one line at 140 characters, so this
    helper rejects line breaks outright and counts every
    character including spaces and the closing full stop,
    because advice that overflows the line never gets read.
    """
    stripped = text.strip()
    return "\n" not in stripped and stripped.endswith(".") and len(stripped) <= 140


def advice_is_actionable_not_vague(text: str) -> bool:
    """Confirm every clause of the advice is a verb you can do.

    Vague sentiments about intelligence help nobody on day
    one, so this helper counts the three imperative habits
    — read, ask, write down — and requires all three to be
    present, so the line stays a checklist, not a poster.
    """
    verbs = ("Read the error twice", "ask before you delete", "write down what you tried")
    return all(verb in text for verb in verbs)


def speaks_to_the_newcomer(text: str) -> bool:
    """Confirm the line closes by addressing the future self.

    The ending reframes the reader as tomorrow's new agent,
    so this helper requires that closing address to be
    present: the person who benefits from today's notes is
    the same agent, arriving fresh again in the morning.
    """
    return text.rstrip().endswith("future you is also a new agent.")


def main() -> None:
    assert names_a_concrete_first_action(ENTRY), "the advice must open with a doable first action"
    assert guards_the_irreversible(ENTRY), "the advice must guard against irreversible deletion"
    assert leaves_a_trail_for_tomorrow(ENTRY), "the advice must tell the agent to write down its tries"
    assert line_fits_limit(ENTRY), "one line, at most 140 characters, ending in a full stop"
    assert speaks_to_the_newcomer(ENTRY), "the line must close by addressing the future self"
    assert advice_is_actionable_not_vague(ENTRY), "every clause must be an action, not a vague sentiment"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
