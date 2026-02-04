#!/usr/bin/env python3
"""Detect potential Bopomofo keyboard cipher in user input.

Reads JSON from stdin with an "input" field.
If the input looks like Bopomofo keyboard cipher, prints a hint to stdout.
"""

import json
import re
import sys

# Bopomofo key categories on US QWERTY keyboard
# A valid Zhuyin syllable: [聲母]? [介音]? [韻母]? [聲調]?
# Max 3 phonetic symbols + 1 tone = 4 keys per syllable

# 聲母 (consonants) - 21 keys
CONSONANTS = set("1qaz2wsxedcrfv5tgbyhn")

# 介音 (medials: ㄧ=u, ㄨ=j, ㄩ=m)
MEDIALS = set("ujm")

# 韻母 (finals, excluding medials which can also serve as finals)
FINALS = set("8ik,9ol.0p;/-")

# 聲調 (tones: 2nd=6, 3rd=3, 4th=4, neutral=7; 1st=space/omit)
TONES = set("3467")

ALL_BOPOMOFO = CONSONANTS | MEDIALS | FINALS | TONES

# Common English words to filter out normal text
ENGLISH_WORDS = {
    "the", "is", "are", "was", "were", "have", "has", "had", "will", "would",
    "can", "could", "should", "this", "that", "what", "how", "why", "when",
    "where", "who", "please", "help", "create", "make", "build", "add", "fix",
    "update", "delete", "remove", "show", "get", "set", "run", "test", "check",
    "hello", "hi", "hey", "yes", "no", "ok", "okay", "thanks", "thank", "sorry",
    "want", "need", "let", "do", "does", "did", "not", "but", "and", "for",
    "with", "from", "into", "about", "just", "all", "also", "like", "use",
    "new", "old", "my", "your", "it", "if", "or", "an", "at", "by", "of",
    "on", "to", "in", "so", "up", "go",
}

HINT = (
    "The user's input appears to contain Bopomofo keyboard cipher text (注音密碼). "
    "Consider using the Bopomofo Crypto skill to decode it. The input likely represents "
    "Chinese characters typed using Zhuyin keyboard mapping on a US QWERTY keyboard."
)


def is_valid_syllable(token: str) -> bool:
    """Validate a token against Zhuyin syllable structure.

    Valid structure (strict order):
      [聲母 consonant]? [介音 medial]? [韻母 final]? [聲調 tone]?

    Rules:
    - At least 1 phonetic symbol (consonant, medial, or final) required
    - Max 3 phonetic symbols + 1 tone = max 4 keys
    - Keys must appear in structural order: consonant → medial → final → tone
    """
    if not token or len(token) > 4:
        return False

    pos = 0
    has_phonetic = False

    # 1. Optional consonant (聲母)
    if pos < len(token) and token[pos] in CONSONANTS:
        has_phonetic = True
        pos += 1

    # 2. Optional medial (介音: ㄧ/ㄨ/ㄩ)
    if pos < len(token) and token[pos] in MEDIALS:
        has_phonetic = True
        pos += 1

    # 3. Optional final (韻母)
    if pos < len(token) and token[pos] in FINALS:
        has_phonetic = True
        pos += 1

    # 4. Optional tone (聲調)
    if pos < len(token) and token[pos] in TONES:
        pos += 1

    # Must have consumed all characters and have at least one phonetic symbol
    return pos == len(token) and has_phonetic


def parse_syllables(text: str) -> list[str]:
    """Parse a string into potential Bopomofo syllables.

    Syllable boundaries:
    1. Tone markers (3/4/6/7) always end a syllable
    2. Space ends a syllable (first tone)
    3. A consonant after a vowel/medial/final starts a new syllable
    """
    syllables = []
    current = ""

    for char in text:
        if char == " ":
            # Space = first tone marker, ends current syllable
            if current:
                syllables.append(current)
                current = ""
            continue

        if char in TONES:
            # Tone marker ends the syllable
            current += char
            syllables.append(current)
            current = ""
            continue

        if char in CONSONANTS and current:
            # A consonant after a medial or final starts a new syllable
            last_char = current[-1]
            if last_char in (MEDIALS | FINALS):
                syllables.append(current)
                current = char
                continue

        current += char

    # Remaining characters form the last syllable (first tone, no trailing space)
    if current:
        syllables.append(current)

    return syllables


def detect(user_input: str) -> bool:
    """Determine if the input is likely Bopomofo keyboard cipher."""

    # Skip if contains Chinese characters
    if re.search(r"[\u4e00-\u9fff]", user_input):
        return False

    # Skip if too long
    if len(user_input) > 100:
        return False

    # Skip if contains non-bopomofo indicators
    if re.search(r"(https?://|www\.|\.com|\.org|@|#|\$|%|\^|&|\*|=|\+|\{|\}|\[|\]|\\)", user_input):
        return False

    # Skip if contains common English words
    words = re.findall(r"[a-z]+", user_input.lower())
    if any(w in ENGLISH_WORDS for w in words if len(w) >= 2):
        return False

    # Parse into syllables and validate
    syllables = parse_syllables(user_input.strip())

    if not syllables:
        return False

    valid_count = sum(1 for s in syllables if is_valid_syllable(s))

    # All parsed tokens must be structurally valid syllables
    if valid_count != len(syllables):
        return False

    # 2+ valid syllables: high confidence
    if valid_count >= 2:
        return True

    # Single syllable: must be at least 2 keys (e.g. "a8" = ㄇㄚ)
    if valid_count == 1 and len(syllables[0].replace(" ", "")) >= 2:
        return True

    return False


def main():
    try:
        payload = json.load(sys.stdin)
    except (json.JSONDecodeError, ValueError):
        sys.exit(0)

    user_input = payload.get("input", "")
    if not user_input:
        sys.exit(0)

    if detect(user_input):
        print(HINT)

    sys.exit(0)


if __name__ == "__main__":
    main()
