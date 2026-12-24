# Uzbek AI Humanizer

**Make ChatGPT, Claude or Gemini text in Uzbek sound human.** This free AI text humanizer finds AI clichés, Russian and English calques and bookish words in Uzbek (Latin and Cyrillic), and says what to write instead. Use it as a Claude Code skill, a Python command line tool or a page in the browser.

[Try it in the browser](https://faxriddinkaromatov49-cell.github.io/uzbek-ai-humanizer/) · [O'zbekcha](README.md) · [Русский](README.ru.md)

![Uzbek AI Humanizer underlining clichés in an Uzbek text](docs/ekran.png)

LLMs write grammatical Uzbek that no one would say out loud: Russian calques such as *amalga oshirmoq* (осуществить), stock openers such as *bugungi kunda* ("nowadays"), and "not only X, but Y" everywhere.

For marketers, bloggers and teachers who draft Uzbek posts with AI, and for developers localizing apps into Uzbek.

- **Browser:** paste text into the page. Nothing leaves your device.
- **Claude Code skill:** `/plugin marketplace add faxriddinkaromatov49-cell/uzbek-ai-humanizer`, then `/plugin install uzbek-ai-humanizer@uzbek-ai-humanizer`. Claude checks the text and rewrites it.
- **Command line:** `pip install git+https://github.com/faxriddinkaromatov49-cell/uzbek-ai-humanizer`, then `uzbek-ai-humanizer post.txt`. Python 3.9+, no dependencies. Flags: `--rasmiy` (formal text, keeps bookish words), `--json`, `--qattiq` (exit code 1 on findings, for CI).

It has 94 rules and reads both Latin and Cyrillic Uzbek. The checker only flags; it never edits your text.

It is **not an AI detector**: people use these phrases too. Most rules rest on everyday usage rather than published sources, and [the table](skills/uzbek-ai-humanizer/references/qoidalar.md) marks which is which (`manba` = sourced, `tajriba` = experience).

New rules are welcome, see [CONTRIBUTING](CONTRIBUTING.md) (in Uzbek). MIT license. Inspired by [blader/humanizer](https://github.com/blader/humanizer).
