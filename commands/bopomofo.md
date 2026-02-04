---
name: bopomofo
description: Decode or encode Bopomofo (Zhuyin) keyboard cipher
arguments:
  - name: text
    description: Keyboard characters to decode (e.g., "su3cl3") or Chinese text to encode (e.g., "你好")
    required: true
user-invocable: true
---

Use the Bopomofo Crypto skill to process the following input: $ARGUMENTS

Determine whether the input is:
1. **Keyboard characters to decode** (e.g., "su3cl3" → 你好): Contains lowercase letters and digits typical of Zhuyin keyboard input
2. **Chinese text to encode** (e.g., "你好" → "su3cl3"): Contains Chinese characters

Perform the appropriate conversion and present the result with a character-by-character breakdown.
