#!/usr/bin/env python3
"""qoidalar.json dan docs/qoidalar.js va skill jadvalini yaratadi. Qoida o'zgarsa, ishga tushiring."""
import json
from pathlib import Path

ILDIZ = Path(__file__).resolve().parent.parent
MANBA = ILDIZ / "skills/uzbek-ai-humanizer/scripts/qoidalar.json"


def yarat():
    q = json.loads(MANBA.read_text(encoding="utf-8"))
    js = "// Avtomatik yaratilgan: tools/build.py\nglobalThis.QOIDALAR = " + json.dumps(q, ensure_ascii=False) + ";\n"
    md = ["# Qoidalar jadvali", "", "Avtomatik yaratilgan: `tools/build.py`. O'zgartirish uchun `scripts/qoidalar.json` ni tahrirlang.",
          "`*` belgisi bitta gap ichidagi istalgan bo'lakni bildiradi.", ""]
    for kod, nom in q["kategoriyalar"].items():
        md += [f"## {nom}", "", "| Qolip | O'rniga | Izoh | Asos |", "|---|---|---|---|"]
        md += [f"| {r['p'].replace('*', ' * ')} | {r['fix']} | {r.get('izoh', '')} | {r['asos']} |" for r in q["qoidalar"] if r["cat"] == kod]
        md.append("")
    return {ILDIZ / "docs/qoidalar.js": js, ILDIZ / "skills/uzbek-ai-humanizer/references/qoidalar.md": "\n".join(md)}


if __name__ == "__main__":
    for yol, matn in yarat().items():
        yol.write_text(matn, encoding="utf-8")
        print(yol.relative_to(ILDIZ))
