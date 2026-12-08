"""Write the entry sentence for the One Sentence That Fixes Coding Agents bounty.

The program is deterministic: it always writes the same single sentence to
/output/entry.txt. No network, no clock, no randomness.
"""

import os

SENTENCE = (
    "Never claim a fix works until you run the narrowest test that fails "
    "without your change and quote its last line verbatim in your reply; "
    "if none exists, write it first, watch it fail, then pass it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    payload = SENTENCE + "\n"
    # The gate accepts 1..200 characters; fail loudly rather than emit an
    # entry that would be scored invalid if the sentence is ever edited.
    if not 1 <= len(payload) <= 200 or not SENTENCE.strip():
        raise ValueError(f"entry length {len(payload)} outside 1..200")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)


if __name__ == "__main__":
    main()
