# Uzbek AI Humanizer: как сделать узбекский текст от ИИ живым

**Текст на узбекском, который написал ChatGPT, Claude или Gemini, звучит неестественно?** Этот бесплатный инструмент находит в нём шаблоны ИИ, кальки с русского и английского и книжные слова, а затем подсказывает, как сказать проще. Работает с латиницей и кириллицей.

[Попробовать в браузере](https://faxriddinkaromatov49-cell.github.io/uzbek-ai-humanizer/) · [O'zbekcha](README.md) · [English](README.en.md)

![Uzbek AI Humanizer подчёркивает шаблоны ИИ в узбекском тексте](docs/ekran.png)

Пригодится SMM-специалистам, копирайтерам, блогерам и учителям, которые пишут на узбекском с помощью ИИ, а также разработчикам и переводчикам, которые локализуют приложения. Страница и подсказки на узбекском языке.

- **Браузер:** вставьте текст на странице. Он никуда не отправляется.
- **Скилл для Claude Code:** `/plugin marketplace add faxriddinkaromatov49-cell/uzbek-ai-humanizer`, затем `/plugin install uzbek-ai-humanizer@uzbek-ai-humanizer`. Claude проверит текст и перепишет его.
- **Командная строка:** `pip install git+https://github.com/faxriddinkaromatov49-cell/uzbek-ai-humanizer`, затем `uzbek-ai-humanizer post.txt`. Нужен только Python 3.9+. Флаги: `--rasmiy` (официальный текст, книжные слова не отмечаются), `--json`, `--qattiq` (код выхода 1, если что-то найдено).

Сейчас в наборе 94 правила. Программа только отмечает места и сама текст не меняет.

Это **не детектор ИИ**: такие выражения пишут и люди. Большинство правил основаны на опыте, а не на опубликованных источниках. В [таблице](skills/uzbek-ai-humanizer/references/qoidalar.md) это указано для каждого правила (`manba` значит «источник», `tajriba` значит «опыт»).

Лицензия MIT. Идея вдохновлена [blader/humanizer](https://github.com/blader/humanizer).
