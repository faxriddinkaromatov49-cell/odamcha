# Qoida qo'shish

Eng kerakli yordam: qulog'ingizga "mashina gapi" bo'lib eshitilgan ibora. Kod yozish shart emas, [issue oching](../../issues/new) va uch narsani yozing: ibora, o'rniga qanday deysiz, qayerda ko'rdingiz.

O'zingiz qo'shmoqchi bo'lsangiz:

1. `skills/uzbek-ai-humanizer/scripts/qoidalar.json` ga qator qo'shing:
   ```json
   { "p": "muhim rol o'yna", "fix": "kerak, ta'sir qiladi", "cat": "kalka", "asos": "tajriba", "izoh": "\"Играть роль\" kalkasi" }
   ```
   - `p`: kichik lotin harfida, oddiy `'` bilan. So'z boshidan qidiradi, qo'shimchalarni o'zi qamraydi. `*` bitta gap ichidagi istalgan bo'lak.
   - `cat`: `bot`, `qolip`, `kalka` yoki `kitobiy`.
   - `asos`: maqola yoki kitobda bo'lsa `manba` (havolasini README'ga qo'shing), bo'lmasa `tajriba`.
   - `except`: shu harflar bilan boshlanadigan, lekin aybsiz so'zlar.
2. `python3 tools/build.py`
3. `python3 -m unittest discover tests`

Qoida odam yozgan yaxshi matnni ko'p belgilasa, uni qo'shmaymiz. Noto'g'ri belgi topsangiz, u haqda ham issue oching.
