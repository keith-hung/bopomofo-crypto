# Bopomofo-to-US-Keyboard Mapping Reference

This document contains the complete mapping between Zhuyin (Bopomofo) symbols and their corresponding keys on a standard US QWERTY keyboard, based on the standard Zhuyin input method layout used in Taiwan.

## Consonants (聲母)

| Bopomofo | Keyboard Key | Pinyin Equivalent |
|----------|-------------|-------------------|
| ㄅ       | 1           | b                 |
| ㄆ       | q           | p                 |
| ㄇ       | a           | m                 |
| ㄈ       | z           | f                 |
| ㄉ       | 2           | d                 |
| ㄊ       | w           | t                 |
| ㄋ       | s           | n                 |
| ㄌ       | x           | l                 |
| ㄍ       | e           | g                 |
| ㄎ       | d           | k                 |
| ㄏ       | c           | h                 |
| ㄐ       | r           | j                 |
| ㄑ       | f           | q                 |
| ㄒ       | v           | x                 |
| ㄓ       | 5           | zh                |
| ㄔ       | t           | ch                |
| ㄕ       | g           | sh                |
| ㄖ       | b           | r                 |
| ㄗ       | y           | z                 |
| ㄘ       | h           | c                 |
| ㄙ       | n           | s                 |

## Vowels / Finals (韻母)

| Bopomofo | Keyboard Key | Pinyin Equivalent |
|----------|-------------|-------------------|
| ㄧ       | u           | i                 |
| ㄨ       | j           | u                 |
| ㄩ       | m           | ü                 |
| ㄚ       | 8           | a                 |
| ㄛ       | i           | o                 |
| ㄜ       | k           | e                 |
| ㄝ       | ,           | ê                 |
| ㄞ       | 9           | ai                |
| ㄟ       | o           | ei                |
| ㄠ       | l           | ao                |
| ㄡ       | .           | ou                |
| ㄢ       | 0           | an                |
| ㄣ       | p           | en                |
| ㄤ       | ;           | ang               |
| ㄥ       | /           | eng               |
| ㄦ       | -           | er                |

## Tones (聲調)

| Tone       | Keyboard Key | Description          |
|-----------|-------------|----------------------|
| 一聲 (1st) | (space)     | High level tone - default, no mark needed when typing |
| 二聲 (2nd) | 6           | Rising tone (ˊ)      |
| 三聲 (3rd) | 3           | Dipping tone (ˇ)     |
| 四聲 (4th) | 4           | Falling tone (ˋ)     |
| 輕聲 (neutral) | 7       | Neutral/light tone (˙) |

## Key Layout Visual Reference

Standard Zhuyin keyboard layout on US QWERTY:

```
Row 1 (number row):
  1(ㄅ)  2(ㄉ)  3(ˇ)  4(ˋ)  5(ㄓ)  6(ˊ)  7(˙)  8(ㄚ)  9(ㄞ)  0(ㄢ)  -(ㄦ)

Row 2 (QWERTY row):
  q(ㄆ)  w(ㄊ)  e(ㄍ)  r(ㄐ)  t(ㄔ)  y(ㄗ)  u(ㄧ)  i(ㄛ)  o(ㄟ)  p(ㄣ)

Row 3 (ASDF row):
  a(ㄇ)  s(ㄋ)  d(ㄎ)  f(ㄑ)  g(ㄕ)  h(ㄘ)  j(ㄨ)  k(ㄜ)  l(ㄠ)  ;(ㄤ)

Row 4 (ZXCV row):
  z(ㄈ)  x(ㄌ)  c(ㄏ)  v(ㄒ)  b(ㄖ)  n(ㄙ)  m(ㄩ)  ,(ㄝ)  .(ㄡ)  /(ㄥ)
```

## Conversion Rules

### Keyboard → Bopomofo → Chinese

1. Parse the input string character by character
2. Map each key to its Bopomofo symbol using the tables above
3. Tone keys (3, 4, 6, 7) or space (1st tone) mark syllable boundaries
4. Each complete syllable (consonant + vowel + tone) maps to a Chinese character
5. Space character between syllable groups acts as word separator in some contexts

### Chinese → Bopomofo → Keyboard

1. Decompose each Chinese character into its Bopomofo reading
2. Map each Bopomofo symbol back to the keyboard key
3. Append the tone key (use space/omit for 1st tone, 6 for 2nd, 3 for 3rd, 4 for 4th, 7 for neutral)

## Common Examples

| Keyboard Input | Bopomofo      | Chinese | Meaning       |
|---------------|---------------|---------|---------------|
| su3           | ㄋㄧˇ        | 你      | you           |
| cl3           | ㄏㄠˇ        | 好      | good          |
| su3cl3        | ㄋㄧˇㄏㄠˇ  | 你好    | hello         |
| 2u04          | ㄉㄧㄢˋ      | 電      | electricity   |
| ck4           | ㄏㄜˋ        | 賀      | congratulate  |
| au4           | ㄇㄧˋ        | 密      | secret        |
| a8            | ㄇㄚ          | 媽      | mother        |
| a86           | ㄇㄚˊ        | 麻      | hemp/numb     |
| a83           | ㄇㄚˇ        | 馬      | horse         |
| a84           | ㄇㄚˋ        | 罵      | scold         |
| a87           | ㄇㄚ˙         | 嗎      | (question)    |
| tp6           | ㄔㄣˊ        | 陳      | (surname Chen)|
| vm,6          | ㄒㄩㄝˊ      | 學      | study/learn   |
