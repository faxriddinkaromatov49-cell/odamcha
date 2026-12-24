# Uzbek AI Humanizer: o'zbekcha AI matnni tabiiy tilga o'girish

**ChatGPT, Claude yoki Gemini yozgan o'zbekcha matn sun'iy eshitiladimi?** Bu bepul vosita undagi AI qoliplari, ruscha va inglizcha kalkalar hamda kitobiy so'zlarni topadi va o'rniga nima deyishni aytadi. Lotin va kirill yozuvida ishlaydi.

*Free AI text humanizer for the Uzbek language: Claude Code skill, command line and browser checker. [English](README.en.md) · [Русский](README.ru.md)*

[**Brauzerda sinab ko'rish**](https://faxriddinkaromatov49-cell.github.io/uzbek-ai-humanizer/) · [Qoidalar](skills/uzbek-ai-humanizer/references/qoidalar.md) · [Qoida qo'shish](CONTRIBUTING.md)

![Uzbek AI Humanizer o'zbekcha matndagi AI qoliplarining tagiga chizib ko'rsatyapti](docs/ekran.png)

| Oldin | Keyin |
|---|---|
| Bugungi kunda sun'iy intellekt ta'lim sohasida muhim rol o'ynaydi. U nafaqat vaqtni tejaydi, balki o'quvchilar tomonidan amalga oshiriladigan xatolarni ham kamaytiradi. | Sun'iy intellekt o'qishda ham asqotyapti. Vaqtni tejaydi, o'quvchi ham kamroq xato qiladi. |

"Oldin"dagi beshta belgini dastur topadi. "Keyin"ni esa odam yoki Claude yozadi: dastur matnni o'zi o'zgartirmaydi.

## Kimga kerak

- **SMM va kopirayterlarga:** Telegram va Instagram postlari AI yozganga o'xshab qolmasin.
- **Blogerlar va ustozlarga:** video ssenariy va dars matni jonli eshitilsin.
- **Tadbirkorlarga:** mijozga yozilgan xat va e'lon sodda bo'lsin.
- **Dasturchi va tarjimonlarga:** ilova va saytning o'zbekcha matnida kalka qolmasin.

## O'rnatish va ishlatish

### Brauzerda

[Sahifani oching](https://faxriddinkaromatov49-cell.github.io/uzbek-ai-humanizer/) va matnni qo'ying. Hech narsa o'rnatilmaydi, matn hech qayerga yuborilmaydi.

### Claude Code skill

Claude matnni tekshiradi va qayta yozadi:

```
/plugin marketplace add faxriddinkaromatov49-cell/uzbek-ai-humanizer
/plugin install uzbek-ai-humanizer@uzbek-ai-humanizer
```

Keyin "shu postni tabiiy o'zbekcha qilib ber" deng.

### Terminalda (Python)

Python 3.9+, boshqa kutubxona kerak emas:

```bash
pip install git+https://github.com/faxriddinkaromatov49-cell/uzbek-ai-humanizer
uzbek-ai-humanizer post.txt
```

```
1-qator  [Tarjima kalkasi] amalga oshiriladi
    -> fe'lning o'zi: to'ladi, sotib oldi, qildi (Ruscha "совершить, осуществить" kalkasi)
```

| Buyruq | Vazifasi |
|---|---|
| `--rasmiy` | Shartnoma, ariza va ilmiy matn uchun: kitobiy so'zlarga tegmaydi |
| `--json` | Natijani JSON qilib beradi |
| `--qattiq` | Belgi topilsa, 1 kodi bilan chiqadi (CI uchun) |

## Nimani topadi

94 ta qoida, to'rt tur. To'liq ro'yxat: [qoidalar jadvali](skills/uzbek-ai-humanizer/references/qoidalar.md).

- **AI qolipi:** "bugungi kunda", "nafaqat..., balki", "muhim ahamiyatga ega"
- **Tarjima kalkasi:** "amalga oshirmoq", "muhim rol o'ynaydi", "o'z navbatida"
- **Kitobiy so'z:** "mazkur", "ushbu", "talab etiladi"
- **Chatbot qoldig'i:** "ajoyib savol", "yana savollaringiz bo'lsa"

Yana uzun gap, "sen" va "siz" aralashgani hamda `oʻ`/`o'` har xil yozilganini ham aytadi.

## Ko'p so'raladigan savollar

**Bu AI detektormi?** Yo'q. Bu iboralarni odam ham yozadi. Natijaga qarab birovni ayblamang.

**AI detektorlardan o'tkazib beradimi?** Bunday va'da yo'q. Maqsad: matn odamga tabiiy o'qilsin.

**Imlo yoki grammatika xatosini tekshiradimi?** Yo'q, faqat uslubni.

**Qoidalar qayerdan olingan?** Jadvalda har birining asosi yozilgan: `manba` yoki `tajriba`. Hozircha ko'pi tajriba. Noto'g'ri belgi ko'rsangiz, issue oching.

## Manbalar

- [To'lovni "amalga oshirmang", dushni qabulda kuttirmang](https://daryo.uz/p/723244), Daryo: "amalga oshirmoq", "tomonidan", "ulashmoq", "dush qabul qilmoq"
- [Kitobiy uslub haqida maqola](https://inlibrary.uz/index.php/esiiw/article/view/125444), inLibrary: "mazkur", "binobarin"
- G'oya [blader/humanizer](https://github.com/blader/humanizer) dan ilhomlangan. Qoidalar o'zbek tili uchun alohida yozilgan.

## Litsenziya

[MIT](LICENSE)
