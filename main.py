#!/usr/bin/env python3
"""One Word for Your Wi-Fi -- variant 4.

Writes a single word describing home Wi-Fi to /output/entry.txt.

The word: "toilet".

The scene is the bathroom door closing behind you: phone in hand, video
half watched, and the moment you sit down the signal is gone. The page
will not load, the video will not buffer, the message will not send.
Every home has this room, the one place the router's reach gives up:
tiles, pipes, mirrors and a wall or two between you and the signal, and
everyone has learned the same lesson, which is to download before you
go in. The joke lands the instant the word is read, because the reader
has lived it, and as a network name on a neighbour's scan list it reads
as a confession: this is the Wi-Fi that deserts you on the toilet.

This angle is deliberately different from the earlier variants:
variant 1 ("peekaboo") was about a network that appears and vanishes,
variant 2 ("onebar") was about how weak the signal is, and variant 3
("microwave") was about interference from a household appliance. This
one is about the dead zone, the room where the signal itself goes to
die, and it names the place rather than the signal, which is why no
explanation is needed to get the joke.
"""

import os

WORD = "toilet"


def validate(word):
    """Mirror the competition gate: 1-20 chars, a single word, no padding.

    Also rejects control and non-printable characters, which the gate's
    single-word rule would otherwise let slip through as invisible junk.
    """
    if not isinstance(word, str):
        raise TypeError("word must be a string")
    if word != word.strip():
        raise ValueError("word must not have surrounding whitespace")
    if not 1 <= len(word) <= 20:
        raise ValueError("word must be 1-20 characters long")
    if word.strip() == "":
        raise ValueError("word must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no spaces")
    if any(not ch.isprintable() for ch in word):
        raise ValueError("word must not contain control or non-printable characters")
    return word


def output_path():
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    return os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    word = validate(WORD)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(word + "\n")


if __name__ == "__main__":
    main()
