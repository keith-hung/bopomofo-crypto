---
name: Bopomofo Crypto
description: >
  This skill should be used when the user provides text that looks like random US keyboard characters
  but is actually Zhuyin (Bopomofo) input (e.g., "su3cl3" meaning "你好"), when the user asks to
  "decode bopomofo", "translate zhuyin keyboard input", "convert keyboard to Chinese",
  "注音密碼", "注音解碼", "bopomofo cipher", or when the user asks to encode Chinese text into
  its keyboard-key representation (e.g., "你好" → "su3cl3"), such as "encode to bopomofo keys",
  "convert Chinese to keyboard", "注音加密", "轉成注音密碼", "鍵盤轉中文", "中文轉鍵盤",
  "zhuyin decode".
version: 0.1.0
---

# Bopomofo Crypto

Bidirectional conversion between US keyboard character sequences and Chinese characters using the standard Zhuyin (Bopomofo) input method layout used in Taiwan.

## Purpose

In Taiwan, the Zhuyin input method maps Bopomofo phonetic symbols to specific keys on a US QWERTY keyboard. When someone types Zhuyin keystrokes without an input method active, the result is a seemingly random string of English letters and numbers — a "Bopomofo cipher." Decode such strings into Chinese and encode Chinese text back into the keyboard sequence.

## Core Concept

Each Chinese character is composed of a Zhuyin syllable: an optional consonant (聲母), a vowel/final (韻母), and a tone mark (聲調). Each component maps to a specific key on the US keyboard.

**Example:** `su3` → `s`=ㄋ, `u`=ㄧ, `3`=ˇ(third tone) → ㄋㄧˇ → 你

## How to Use This Skill

### Decoding (Keyboard → Chinese)

When the user provides a string of keyboard characters to decode:

1. Load `references/mapping.md` to access the complete key-to-Bopomofo mapping tables
2. Parse the input left-to-right, mapping each character to its Bopomofo symbol
3. Identify syllable boundaries using tone markers:
   - `3` = third tone (ˇ)
   - `4` = fourth tone (ˋ)
   - `6` = second tone (ˊ)
   - `7` = neutral tone (˙)
   - First tone has no explicit marker; a syllable ends when the next consonant begins, at a space, or at end of string
4. Combine each syllable's Bopomofo symbols and determine the corresponding Chinese character
5. Present the result with a breakdown showing: keyboard input → Bopomofo → Chinese character

**Output format example:**
```
Input:  su3cl3
Result: 你好

Breakdown:
  su3 → ㄋㄧˇ → 你
  cl3 → ㄏㄠˇ → 好
```

### Encoding (Chinese → Keyboard)

When the user provides Chinese text to encode:

1. Load `references/mapping.md` to access the complete Bopomofo-to-key mapping tables
2. Decompose each Chinese character into its Bopomofo pronunciation
3. Map each Bopomofo symbol to its keyboard key
4. Append the tone key (omit for first tone, add `6`/`3`/`4`/`7` for 2nd/3rd/4th/neutral)
5. Concatenate all syllables to produce the keyboard sequence

**Output format example:**
```
Input:  你好
Result: su3cl3

Breakdown:
  你 → ㄋㄧˇ → su3
  好 → ㄏㄠˇ → cl3
```

### Handling Full Sentences

For sentences with multiple words:

- Decode/encode character by character
- Preserve punctuation and spaces as-is
- Present the full decoded/encoded sentence followed by a character-by-character breakdown

### Handling Ambiguity

Some keyboard sequences may be ambiguous (multiple valid syllable parses). When ambiguity arises:

- Prefer the parse that produces common, meaningful Chinese words
- Present the most likely interpretation first
- Mention alternative interpretations if they are plausible

## Syllable Boundary Detection

Correctly splitting a keyboard string into syllables is critical. Apply these rules in order:

1. **Tone markers are terminators:** `3`, `4`, `6`, `7` always end a syllable
2. **Consonant starts a new syllable:** When a consonant key appears after a vowel (and no tone marker), it starts a new syllable (previous syllable is first tone)
3. **Space as first-tone marker:** A space after vowels explicitly marks first tone and ends the syllable
4. **Context-sensitive digits:** `3`, `4`, `6`, `7` in isolation are tone markers; but some are also consonant/vowel keys — resolve by context (position within syllable)

### Digit Disambiguation

Some number keys serve dual roles:

| Key | As Bopomofo Symbol | As Tone  |
|-----|-------------------|----------|
| 1   | ㄅ (consonant)    | —        |
| 2   | ㄉ (consonant)    | —        |
| 3   | —                 | 3rd tone (ˇ) |
| 4   | —                 | 4th tone (ˋ) |
| 5   | ㄓ (consonant)    | —        |
| 6   | —                 | 2nd tone (ˊ) |
| 7   | —                 | Neutral (˙)  |
| 8   | ㄚ (vowel)        | —        |
| 9   | ㄞ (vowel)        | —        |
| 0   | ㄢ (vowel)        | —        |

Keys `3`, `4`, `6`, `7` are tone-only (never consonant/vowel). Keys `1`, `2`, `5`, `8`, `9`, `0` are symbol-only (never tones). This eliminates ambiguity for digit keys.

## Additional Resources

### Reference Files

- **`references/mapping.md`** — Complete Bopomofo-to-keyboard mapping tables, visual keyboard layout, and conversion examples. Load this file when performing any conversion.
