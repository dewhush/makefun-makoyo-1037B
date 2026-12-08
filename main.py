#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents: writes one 138-character system
prompt line to /output/entry.txt.

Failure mode: the broken verification loop. An agent reads its own diff,
decides the change looks right, and reports success without ever running
the test that would contradict it.

Candidates, scored 1-5 on the five judge criteria in order (on-subject
failure mode; paste-ready precision; closes a skipped loop; short and
memorable; a fix an engineer recognises, not generic advice):

1. 150 chars, 5+5+5+4+5 = 24
   "Never call a task done from reading the code: run the tests that cover
   your change, paste the command and output, and state what you could not
   verify."
   Names the failure, the check, the evidence and the unverified items;
   only loses a point for sitting at the top of the short range.

2. 132 chars, 5+5+5+4+4 = 23
   "After every edit, run the narrowest test that covers it and paste the
   command and result; never report done from code you only read."
   Strong and concrete; "code you only read" is a little colloquial.

3. 119 chars, 5+4+5+4+4 = 22
   "Before using any function, confirm it exists in the installed library;
   if you cannot, say so and do not invent the API."
   Closes the hallucinated-API loop, but "any function" is broad and the
   confirmation step is left implicit.

4. 133 chars, 5+4+5+4+5 = 23
   "Never report success without the evidence: paste the exact command you
   ran and its output, or state plainly what you could not check."
   Good principle; "the evidence" needs decoding before it can be acted on.

5. 141 chars, 5+4+5+4+4 = 22
   "Every import and function you add, verify against the installed library
   first; if it is missing, report that instead of writing a workaround."
   Catches invented APIs; "workaround" invites interpretation.

6. 105 chars, 5+4+3+5+4 = 21
   "When a check cannot run, write its name and the error in your final
   message instead of reporting success."
   Memorable, but names no concrete check to run first.

7. 128 chars, 4+4+3+4+3 = 18
   "Write the smallest change that passes the tests, run those tests, and
   stop; do not add abstractions the request did not ask for."
   Mixes verification with scope advice, so neither lands cleanly.

8. 141 chars, 5+5+5+4+5 = 24
   "Never call work done from reading code: run the tests covering your
   change, paste the command and output, and name what you could not
   verify."
   Review challenger. Same three elements as 1, 9 chars shorter, but still
   above the top of the short range.

9. 138 chars, 5+5+5+5+5 = 25  <- WINNER
   "Never call work done from reading code: run the tests covering your
   change, paste the command and output, state what you could not verify."
   Keeps the check, the evidence and the unverified items; "and" between
   the last two imperatives is the only thing dropped to get under 140.

10. 133 chars, 5+4+5+5+5 = 24
    "Never call work done from reading code: run tests covering your
    change, paste the command and output, name what you could not verify."
    Shorter still, but the clipped "run tests" and "name" cost precision.

11. 136 chars, 5+5+5+5+4 = 24
    "Don't call work done from reading code: run the tests covering your
    change, paste the command and output, say what you could not verify."
    "Don't" and "say" read more casually than the imperative it replaces.

Stdlib only; no network; reads nothing outside this file.
"""

from pathlib import Path

MAX_CHARS = 200

# Candidate 9, concatenated so the source lines stay short. Joined it is
# exactly one line and exactly 138 characters.
ENTRY = (
    "Never call work done from reading code: run the tests covering your "
    "change, paste the command and output, state what you could not verify."
)


def check_entry(text: str) -> None:
    """Fail fast unless the text is one non-blank line of 1-200 chars."""
    if not text.strip():
        raise AssertionError("entry must not be blank or whitespace-only")
    if "\n" in text or "\r" in text:
        raise AssertionError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise AssertionError("entry must be 1-200 characters")
    if text != text.rstrip():
        raise AssertionError("entry must not end with whitespace")


check_entry(ENTRY)
assert len(ENTRY) == 138, "entry must be exactly 138 characters"


def main() -> None:
    check_entry(ENTRY)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    # Read it back: a short write or a stray newline must fail loudly
    # here, not silently ship an entry the gate would refuse.
    if target.read_text(encoding="utf-8") != ENTRY:
        raise AssertionError("entry.txt does not match ENTRY after writing")


if __name__ == "__main__":
    main()
