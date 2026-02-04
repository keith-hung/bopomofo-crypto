# bopomofo-cipher

A Claude Code plugin that encodes and decodes text using Zhuyin (Bopomofo) keyboard mapping as a cipher.

## What is Bopomofo Cipher?

In Taiwan, the Zhuyin (注音) input method maps phonetic symbols to keys on a US QWERTY keyboard. When someone types Zhuyin keystrokes without an input method active, the result looks like random English characters — a "Bopomofo cipher."

For example: `su3cl3` → ㄋㄧˇ ㄏㄠˇ → **你好**

## Features

- **Decode**: Convert keyboard character sequences into Chinese text (`su3cl3` → `你好`)
- **Encode**: Convert Chinese text into keyboard sequences (`你好` → `su3cl3`)
- **Auto-detection hook**: Automatically detects Bopomofo-encoded input in user prompts via a `UserPromptSubmit` hook

## Usage

### Slash command

```
/bopomofo su3cl3
/bopomofo 你好
```

### Natural language

The plugin's skill activates when you mention keywords like "注音密碼", "bopomofo cipher", "decode bopomofo", etc.

## Installation

```bash
claude plugin add /path/to/bopomofo-cipher
```

> **Note:** Marketplace installation is coming soon. Stay tuned!

## License

MIT
