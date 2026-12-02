# FitZone — COCOMO bo'yicha loyiha hajmini baholash

L7 laboratoriya ishi doirasida bajarilgan hisob-kitob. Baholash uchun **Basic COCOMO (organic)** modeli va qo'shimcha xarajat omillari (EAF) qo'llandi.

## 1. Manba kod hajmi

Hajm `cloc` usulida emas, balki fizik satrlar bo'yicha o'lchandi:

| Komponent | Fayl | Satr |
|---|---|---:|
| HTML skeleti | `src/template.html` | 128 |
| CSS | `src/app.css` | 603 |
| JavaScript yadro | `src/app1.js` | 699 |
| JavaScript sahifalar | `src/app2.js` | 666 |
| JavaScript formalar | `src/app3.js` | 881 |
| **Jami** | `index.html` | **2 979** |

Yakuniy `index.html` hajmi — **159 KB**. Satrlar soni 2,98 KLOC deb qabul qilindi (1 KLOC = 1000 satr).

> Hujjat, diagramma va README satrlari hisobga olinmagan, chunki COCOMO dasturiy ta'minot hajmini baholaydi.

## 2. Basic COCOMO hisobi

Organic turi uchun koeffitsiyentlar: `a = 2.4`, `b = 1.05`, `c = 2.5`, `d = 0.38`.

```text
E = a × (KLOC)^b = 2.4 × (2.98)^1.05 = 7.55 kishi-oy
D = c × (E)^d   = 2.5 × (7.55)^0.38 = 5.39 oy
P = E / D       = 7.55 / 5.39 = 1.40 kishi
```

| Ko'rsatkich | Qiymat |
|---|---:|
| Mehnat sarfi (E) | 7,55 kishi-oy |
| Davomiylik (D) | 5,39 oy |
| O'rtacha jamoa (P) | 1,4 kishi |
| Unumdorlik | 0,39 KLOC / kishi-oy |

## 3. Intermediate COCOMO va EAF

Loyiha kichik, backend’siz va tayyor brauzer API’lariga asoslangan. Xarajat omillaridan faqat real ta'sir qiladiganlari tanlandi:

| Omil | Baho | Ko'paytiruvchi | Asos |
|---|---|---:|---|
| ACAP — tahlilchi malakasi | Yuqori | 0,85 | Talaba HTML/CSS/JS’ni yaxshi biladi |
| DATA — ma'lumot hajmi | O'rtacha | 0,94 | 20–50 mijoz, 500 tagacha to'lov |
| CPLX — murakkablik | O'rtacha | 1,00 | Standart CRUD, murakkab algoritm yo'q |
| PCAP — dasturchi malakasi | Yuqori | 1,00 | Mustaqil ishlash |
| TOOL — vositalar | Yaxshi | 0,90 | VS Code, Git, GitHub, brauzer DevTools |
| SCED — jadval cheklovi | O'rtacha | 1,00 | 14 hafta, qat'iy emas |
| **EAF** | | **0,72** | |

```text
E_adj = 7.55 × 0.72 = 5.43 kishi-oy
D_adj = 2.5 × (5.43)^0.38 = 4.76 oy
P_adj = 5.43 / 4.76 = 1.14 kishi
```

## 4. Xarajat bahosi

Shartli oylik stavka — 2 800 000 so'm (bitta dasturchi uchun).

```text
Xarajat = 5.43 × 2 800 000 = 15 203 115 so'm
```

| Modda | Summa |
|---|---:|
| Mehnat sarfi | 15 203 000 so'm |
| GitHub, VS Code, brauzer | 0 so'm (bepul tarif) |
| Domen va hosting | 0 so'm (GitHub Pages) |
| Zaxira (10%) | 1 520 000 so'm |
| **Jami** | **16 723 000 so'm** |

Rejadagi 15 mln so'm byudjetdan 11% oshiq. Farq zaxira hisobidan qoplanadi yoki hisobot hajmi qisqartiriladi.

## 5. Haqiqiy sarf bilan taqqoslash

| Ko'rsatkich | COCOMO (EAF bilan) | Haqiqiy |
|---|---:|---:|
| Davomiylik | 4,76 oy | 3,5 oy (14 hafta) |
| Mehnat sarfi | 5,43 kishi-oy | ≈ 2,2 kishi-oy |
| Jamoa | 1,14 kishi | 1 talaba + maslahatchi |
| Kod hajmi | 2,98 KLOC | 2,98 KLOC |

Farqning asosiy sabablari:

1. **Qayta ishlatish.** Modal, jadval va forma naqshlari bir marta yozilib, barcha sahifalarda qo'llandi.
2. **Backend yo'qligi.** Autentifikatsiya, API, ma'lumotlar bazasi serveri va deploy infratuzilmasi talab qilinmadi.
3. **Tayyor platformalar.** GitHub Pages, Actions va brauzer `localStorage` xizmatlari tayyor.
4. **Kichik jamoa.** COCOMO 1,14 kishini nazarda tutadi, amalda bitta talaba ishladi; muloqot xarajatlari deyarli nolga teng.

Shunga qaramay, COCOMO bahosi loyihaning yuqori chegarasini ko'rsatdi va vaqt zaxirasini rejalashtirishda foydali bo'ldi.

## 6. Xulosa

- Kod hajmi: **2,98 KLOC**.
- Basic COCOMO: **7,55 kishi-oy**, **5,39 oy**.
- Intermediate COCOMO (EAF = 0,72): **5,43 kishi-oy**, **4,76 oy**.
- Haqiqiy sarf: **≈ 2,2 kishi-oy**, **3,5 oy**.
- Modeldagi farq 59% ni tashkil etadi; sabablari 5-bo'limda tahlil qilingan.

## 7. Havolalar

- Repozitoriy: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi
- COCOMO hujjati: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/blob/main/docs/COCOMO.md
- Release v1.0: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/releases/tag/v1.0
- Demo: https://bobur236.github.io/sport-zali-boshqaruv-tizimi/
