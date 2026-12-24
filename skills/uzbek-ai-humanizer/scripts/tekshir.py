#!/usr/bin/env python3
"""uzbek-ai-humanizer: o'zbekcha matndagi AI qoliplari, kalkalar va kitobiy so'zlarni topadi.

    python3 tekshir.py matn.txt
    echo "matn" | python3 tekshir.py -

Qoidalar qoidalar.json faylida. docs/humanizer.js shu mantiqning brauzer nusxasi:
birini o'zgartirsangiz, ikkinchisini ham o'zgartiring (tests/ ularni solishtiradi).
"""
import argparse
import json
import re
import sys
from pathlib import Path

QOIDALAR = json.loads((Path(__file__).parent / "qoidalar.json").read_text(encoding="utf-8"))

APOSTROFLAR = "'‘’ʻʼ`´"
UZUN_GAP = 20

KIRILL = dict(zip("абвгджзийклмнопрстуфхцъыэқҳ", "a b v g d j z i y k l m n o p r s t u f x s ' i e q h".split()))
KIRILL.update({"ё": "yo", "ч": "ch", "ш": "sh", "щ": "sh", "ь": "", "ю": "yu", "я": "ya", "ў": "o'", "ғ": "g'"})
YE_DAN_OLDIN = set("аеёиоуэюяўъь")


def normallashtir(matn):
    """Kichik harf, bitta apostrof, kirilldan lotinga. Har belgining asl o'rnini ham qaytaradi."""
    chiqish, orin = [], []
    for i, asl in enumerate(matn):
        if asl in APOSTROFLAR:
            yangi = "'"
        elif asl.isspace():
            yangi = "" if chiqish and chiqish[-1] == " " else " "
        else:
            kichik = asl.lower()
            if kichik == "е":
                oldingi = matn[i - 1].lower() if i else ""
                yangi = "ye" if not oldingi.isalpha() or oldingi in YE_DAN_OLDIN else "e"
            else:
                yangi = KIRILL.get(kichik, kichik)
        for belgi in yangi:
            chiqish.append(belgi)
            orin.append(i)
    return "".join(chiqish), orin


def _regex(qolip):
    # "*" bitta gap ichidagi istalgan bo'lak
    qismlar = [re.escape(q) for q in qolip.split("*")]
    return re.compile(r"(?<![a-z'])" + r"[^.!?]{1,80}?".join(qismlar))


_TAYYOR = [(_regex(q["p"]), q) for q in QOIDALAR["qoidalar"]]


def _topilmalar(matn, uslub):
    norm, orin = normallashtir(matn)
    xom = []
    for regex, qoida in _TAYYOR:
        if uslub == "rasmiy" and qoida["cat"] == "kitobiy":
            continue
        for m in regex.finditer(norm):
            if any(norm.startswith(istisno, m.start()) for istisno in qoida.get("except", [])):
                continue
            xom.append((m.start(), m.end(), qoida))
    # Uzunroq topilma ustidan tushgan qisqasini yutadi ("mavjud emas" > "mavjud")
    xom.sort(key=lambda x: (x[0] - x[1], x[0]))
    qolgan = []
    for bosh, oxir, qoida in xom:
        if all(oxir <= b or bosh >= o for b, o, _ in qolgan):
            qolgan.append((bosh, oxir, qoida))
    qolgan.sort(key=lambda x: x[0])
    natija = []
    for bosh, oxir, qoida in qolgan:
        # So'zning qolgan qo'shimchasini ham qamrab ol
        while oxir < len(norm) and re.match(r"[a-z']", norm[oxir]) and norm[oxir - 1] not in " ,":
            oxir += 1
        a, b = orin[bosh], orin[oxir - 1] + 1
        natija.append({
            "bosh": a,
            "oxir": b,
            "qator": matn.count("\n", 0, a) + 1,
            "matn": matn[a:b],
            "tur": qoida["cat"],
            "tavsiya": qoida["fix"],
            "izoh": qoida.get("izoh", ""),
        })
    return natija


def _uslub_belgilari(matn):
    norm, _ = normallashtir(matn)
    belgilar = []
    for gap in re.split(r"(?<=[.!?])\s+|\n+", matn.strip()):
        soni = len(gap.split())
        if soni > UZUN_GAP:
            belgilar.append(f"Uzun gap ({soni} so'z): {gap[:50].strip()}...")
    sen = re.search(r"(?<![a-z'])sen(i|ing|ga|da|dan)?(?![a-z'])", norm)
    siz = re.search(r"(?<![a-z'])siz(ni|ning|ga|da|dan)?(?![a-z'])", norm)
    if sen and siz:
        belgilar.append("Bitta matnda ham \"sen\", ham \"siz\" bor. Bittasini tanlang.")
    turlari = set(re.findall(rf"(?<=[oOgG])[{APOSTROFLAR}]", matn))
    if len(turlari) > 1:
        belgilar.append(f"o' va g' {len(turlari)} xil belgi bilan yozilgan. Bittasini tanlang.")
    return belgilar


def tekshir(matn, uslub="jonli"):
    """Matnni tekshiradi. uslub="rasmiy" bo'lsa, kitobiy so'zlar belgilanmaydi."""
    topilmalar = _topilmalar(matn, uslub)
    sozlar = len(matn.split())
    return {
        "sozlar": sozlar,
        "soni": len(topilmalar),
        "zichlik": round(len(topilmalar) * 100 / sozlar, 1) if sozlar else 0.0,
        "topilmalar": topilmalar,
        "uslub": _uslub_belgilari(matn),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(prog="uzbek-ai-humanizer", description="O'zbekcha matndagi AI qoliplari, kalkalar va kitobiy so'zlarni topadi.")
    ap.add_argument("fayl", nargs="?", default="-", help="matn fayli, yoki - (stdin)")
    ap.add_argument("--rasmiy", action="store_true", help="kitobiy so'zlarni belgilama (hujjat, ilmiy matn)")
    ap.add_argument("--json", action="store_true", help="natijani JSON qilib chiqar")
    ap.add_argument("--qattiq", action="store_true", help="biror narsa topilsa, 1 kodi bilan chiq (CI uchun)")
    a = ap.parse_args(argv)
    try:
        matn = sys.stdin.read() if a.fayl == "-" else Path(a.fayl).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as xato:
        print(f"Faylni o'qib bo'lmadi: {xato}", file=sys.stderr)
        return 2
    natija = tekshir(matn, "rasmiy" if a.rasmiy else "jonli")
    if a.json:
        print(json.dumps(natija, ensure_ascii=False, indent=2))
    else:
        for t in natija["topilmalar"]:
            tur = QOIDALAR["kategoriyalar"][t["tur"]]
            izoh = f" ({t['izoh']})" if t["izoh"] else ""
            korinish = " ".join(t["matn"].split())
            print(f"{t['qator']}-qator  [{tur}] {korinish}\n    -> {t['tavsiya']}{izoh}")
        for b in natija["uslub"]:
            print(f"*  {b}")
        print(f"\n{natija['sozlar']} so'zda {natija['soni']} ta belgi (100 so'zga {natija['zichlik']}).")
    return 1 if a.qattiq and natija["soni"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
