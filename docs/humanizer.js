// skills/uzbek-ai-humanizer/scripts/tekshir.py mantiqining brauzer nusxasi. Ikkalasini birga o'zgartiring.
(function (root) {
  const APOSTROFLAR = "'‘’ʻʼ`´";
  const UZUN_GAP = 20;
  const KIRILL = { ё: "yo", ч: "ch", ш: "sh", щ: "sh", ь: "", ю: "yu", я: "ya", ў: "o'", ғ: "g'" };
  const lotin = "a b v g d j z i y k l m n o p r s t u f x s ' i e q h".split(" ");
  [..."абвгджзийклмнопрстуфхцъыэқҳ"].forEach((h, i) => (KIRILL[h] = lotin[i]));
  const YE_DAN_OLDIN = "аеёиоуэюяўъь";
  const harfmi = (s) => /^\p{L}$/u.test(s);

  function normallashtir(matn) {
    let chiqish = "";
    const orin = [];
    for (let i = 0; i < matn.length; i++) {
      const asl = matn[i];
      let yangi;
      if (APOSTROFLAR.includes(asl)) yangi = "'";
      else if (/\s/.test(asl)) yangi = chiqish.endsWith(" ") ? "" : " ";
      else {
        const kichik = asl.toLowerCase();
        if (kichik === "е") {
          const oldingi = i ? matn[i - 1].toLowerCase() : "";
          yangi = !harfmi(oldingi) || YE_DAN_OLDIN.includes(oldingi) ? "ye" : "e";
        } else yangi = KIRILL[kichik] ?? kichik;
      }
      for (let k = 0; k < yangi.length; k++) orin.push(i);
      chiqish += yangi;
    }
    return { norm: chiqish, orin };
  }

  const qochir = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  const regex = (p) => new RegExp("(?<![a-z'])" + p.split("*").map(qochir).join("[^.!?]{1,80}?"), "g");
  const sozlar = (s) => s.split(/\s+/).filter(Boolean).length;

  function topilmalar(matn, uslub, qoidalar) {
    const { norm, orin } = normallashtir(matn);
    const xom = [];
    for (const q of qoidalar) {
      if (uslub === "rasmiy" && q.cat === "kitobiy") continue;
      for (const m of norm.matchAll(regex(q.p))) {
        if ((q.except || []).some((e) => norm.startsWith(e, m.index))) continue;
        xom.push([m.index, m.index + m[0].length, q]);
      }
    }
    xom.sort((x, y) => x[0] - x[1] - (y[0] - y[1]) || x[0] - y[0]);
    const qolgan = [];
    for (const x of xom) if (qolgan.every((y) => x[1] <= y[0] || x[0] >= y[1])) qolgan.push(x);
    qolgan.sort((x, y) => x[0] - y[0]);
    return qolgan.map(([bosh, oxir, q]) => {
      while (oxir < norm.length && /[a-z']/.test(norm[oxir]) && !" ,".includes(norm[oxir - 1])) oxir++;
      const a = orin[bosh], b = orin[oxir - 1] + 1;
      return {
        bosh: a, oxir: b, qator: matn.slice(0, a).split("\n").length, matn: matn.slice(a, b),
        tur: q.cat, tavsiya: q.fix, izoh: q.izoh || "",
      };
    });
  }

  function uslubBelgilari(matn) {
    const { norm } = normallashtir(matn);
    const belgilar = [];
    for (const gap of matn.trim().split(/(?<=[.!?])\s+|\n+/)) {
      const soni = sozlar(gap);
      if (soni > UZUN_GAP) belgilar.push(`Uzun gap (${soni} so'z): ${gap.slice(0, 50).trim()}...`);
    }
    if (/(?<![a-z'])sen(i|ing|ga|da|dan)?(?![a-z'])/.test(norm) && /(?<![a-z'])siz(ni|ning|ga|da|dan)?(?![a-z'])/.test(norm))
      belgilar.push('Bitta matnda ham "sen", ham "siz" bor. Bittasini tanlang.');
    const turlari = new Set(matn.match(new RegExp(`(?<=[oOgG])[${APOSTROFLAR}]`, "g")) || []);
    if (turlari.size > 1) belgilar.push(`o' va g' ${turlari.size} xil belgi bilan yozilgan. Bittasini tanlang.`);
    return belgilar;
  }

  function tekshir(matn, uslub, qoidalar) {
    const t = topilmalar(matn, uslub || "jonli", qoidalar || root.QOIDALAR.qoidalar);
    const n = sozlar(matn);
    return { sozlar: n, soni: t.length, zichlik: n ? Math.round((t.length * 1000) / n) / 10 : 0, topilmalar: t, uslub: uslubBelgilari(matn) };
  }

  if (typeof module !== "undefined") module.exports = { tekshir };
  else root.humanizer = { tekshir };
})(globalThis);
