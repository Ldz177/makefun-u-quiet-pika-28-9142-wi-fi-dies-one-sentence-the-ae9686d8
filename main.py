#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

The whole entry is one sentence, so every clause has to earn its place.

The setup names a backup plan that is proudly low-tech: a porch-flashlight
group chat. That is funnier than a generic promise to "go outside and talk"
because it keeps the shape of modern messaging -- a group chat, with
participants, signals, and social rules -- while replacing the entire
internet with people standing on porches blinking torches at each other.
The technology collapses; the group-chat behaviour does not.

The middle of the sentence then does the specific-detail work. Two blinks
mean yes, three blinks mean no. Giving the protocol exact counts makes it
sound pre-negotiated, as if the street held a meeting about this. Absurd
systems are funnier when they are administered seriously, and the numbers
sell that seriousness in only a few words.

The ending twists from information to attitude. One long glare stands for
'per my last blink', borrowing the passive-aggressive language of office
email and translating it into flashlight. That is the real backup-plan
joke: even with no Wi-Fi, people would rebuild not just communication,
but follow-ups, mild resentment, and being left on read -- here, left on
blinked.

This script mirrors that simplicity. It is deterministic, offline, and
takes no input. It writes the sentence to /output/entry.txt (creating the
directory if needed), falls back to ./entry.txt if /output is not
writable, and prints the sentence to stdout.
"""

import os


# Final entry text -- do not edit. It is exactly 141 characters including
# the closing period. Structure: condition ("If Wi-Fi dies"), plan
# ("porch-flashlight group chat"), protocol (two / three blinks), then
# the tonal punchline (one long glare for 'per my last blink').
ENTRY: str = (
    "If Wi-Fi dies, my backup plan is a porch-flashlight group chat: "
    "two blinks for yes, three for no, and one long glare for "
    "'per my last blink'."
)

# Preferred output location, plus the local fallback used when /output
# cannot be created or written in the current environment.
OUTPUT_DIR: str = "/output"
OUTPUT_PATH: str = os.path.join(OUTPUT_DIR, "entry.txt")
FALLBACK_PATH: str = os.path.join(".", "entry.txt")


def _write_to(path: str) -> str:
    """Write ENTRY (plus a trailing newline) to *path* and return it.

    A single trailing newline keeps the file friendly to text tools and
    diffs without changing the sentence itself.
    """
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


def write_entry() -> str:
    """Save ENTRY to /output/entry.txt, or ./entry.txt as a fallback.

    The /output directory is created first when missing; exist_ok=True
    makes repeat runs idempotent. Any OSError while creating or writing
    under /output (missing mount, read-only filesystem, permissions)
    switches to the current-directory fallback instead of failing, so the
    entry is always persisted somewhere predictable.
    """
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        return _write_to(OUTPUT_PATH)
    except OSError:
        return _write_to(FALLBACK_PATH)


def main() -> None:
    """Write the entry file and print the exact sentence.

    Printing guarantees the final sentence is visible on stdout in every
    environment, regardless of which file path ended up being used.
    """
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
