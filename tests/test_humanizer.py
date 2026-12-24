import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ILDIZ / "skills/uzbek-ai-humanizer/scripts"), str(ILDIZ / "tools")]

from build import yarat  # noqa: E402
from tekshir import QOIDALAR, main, tekshir  # noqa: E402

NAMUNALAR = [
    "Bugungi kunda sun'iy intellekt muhim ahamiyatga ega.",
    "Бугунги кунда сунъий интеллект муҳим аҳамиятга эга. Ушбу ечимга эга масала.",
    "Bu nafaqat tez, balki arzon ham.\nBu nafaqat tez. Balki arzondir.",
    "Dengizda mavjudotlar ko'p. Joy mavjud emas. Vaqt mavjud.",
    "Oʻzbekiston go'zal. O’quvchilar tomonidan amalga oshirildi.",
    "Sen bilasan, sizga aytdim. 😀 Mazkur gap emojidan keyin keldi.",
    "Dahshat zo'r chiqibdi, rahmat!",
    "",
    " ".join(["so'z"] * 25) + ".",
]


def matnlar(s, uslub="jonli"):
    return [t["matn"] for t in tekshir(s, uslub)["topilmalar"]]


class Tekshiruv(unittest.TestCase):
    def test_asosiy(self):
        self.assertEqual(matnlar(NAMUNALAR[0]), ["Bugungi kunda", "muhim ahamiyatga ega"])

    def test_qoshimcha_bilan(self):
        self.assertEqual(matnlar("To'lovni amalga oshirdik."), ["amalga oshirdik"])

    def test_kirill(self):
        self.assertEqual(matnlar(NAMUNALAR[1]), ["Бугунги кунда", "муҳим аҳамиятга эга", "Ушбу", "ечимга эга"])

    def test_gap_chegarasi(self):
        self.assertEqual(matnlar(NAMUNALAR[2]), ["nafaqat tez, balki"])

    def test_istisno_va_uzun_topilma(self):
        self.assertEqual(matnlar(NAMUNALAR[3]), ["mavjud emas", "mavjud"])

    def test_jonli_matn_toza(self):
        self.assertEqual(matnlar(NAMUNALAR[6]), [])

    def test_rasmiy_uslub(self):
        self.assertEqual(matnlar("Mazkur qaror amalga oshirildi.", "rasmiy"), ["amalga oshirildi"])

    def test_uslub_belgilari(self):
        self.assertEqual(len(tekshir(NAMUNALAR[4])["uslub"]), 1)
        self.assertIn("sen", tekshir(NAMUNALAR[5])["uslub"][0])
        self.assertIn("25", tekshir(NAMUNALAR[8])["uslub"][0])

    def test_har_qoida_ozini_topadi(self):
        for q in QOIDALAR["qoidalar"]:
            with self.subTest(q["p"]):
                self.assertTrue(matnlar(q["p"].replace("*", " narsa ")))

    def test_qoidalar_takrorlanmaydi(self):
        p = [q["p"] for q in QOIDALAR["qoidalar"]]
        self.assertEqual(len(p), len(set(p)))

    def test_yoq_fayl(self):
        self.assertEqual(main(["/yoq/fayl.txt"]), 2)

    def test_yaratilgan_fayllar_yangi(self):
        for yol, matn in yarat().items():
            self.assertEqual(yol.read_text(encoding="utf-8"), matn, "tools/build.py ni ishga tushiring")

    @unittest.skipUnless(shutil.which("node"), "node yo'q")
    def test_js_python_bilan_bir_xil(self):
        kod = ("require('./docs/qoidalar.js');const o=require('./docs/humanizer.js');"
               "const m=JSON.parse(require('fs').readFileSync(0,'utf8'));"
               "console.log(JSON.stringify(m.map(([s,u])=>o.tekshir(s,u))))")
        juftlar = [[s, u] for s in NAMUNALAR for u in ("jonli", "rasmiy")]
        r = subprocess.run(["node", "-e", kod], input=json.dumps(juftlar), capture_output=True, text=True, cwd=ILDIZ, check=True)
        for (s, u), js in zip(juftlar, json.loads(r.stdout)):
            py = tekshir(s, u)
            # JS o'rinlari UTF-16 birligida, shuning uchun emoji bor matnda farq qiladi
            for t in py["topilmalar"] + js["topilmalar"]:
                t.pop("bosh"), t.pop("oxir")
            self.assertEqual(py, js, s)


if __name__ == "__main__":
    unittest.main()
