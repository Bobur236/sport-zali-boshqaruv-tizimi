# FitZone — sport zalini boshqarish tizimi

[![CI](https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/actions/workflows/ci.yml/badge.svg)](https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/actions/workflows/ci.yml)
[![Demo](https://img.shields.io/badge/demo-online-c9f24a)](https://bobur236.github.io/sport-zali-boshqaruv-tizimi/)
[![Version](https://img.shields.io/badge/version-1.0.0-1fa895)](https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/releases)
[![License](https://img.shields.io/badge/license-MIT-8fb7f4)](LICENSE)

**FitZone** — sport zalida mijozlar, abonementlar, trenerlar, mashg'ulotlar va to'lovlarni bitta oynada boshqarish uchun yaratilgan yagona sahifali veb-ilova. Loyiha Urganch davlat universiteti Kompyuter injiniring fakulteti KIDT yo'nalishidagi “Loyihalarni boshqarish” fani doirasida tayyorlangan.

## Demo

🔗 **https://bobur236.github.io/sport-zali-boshqaruv-tizimi/**

Ilova to'liq brauzerda ishlaydi. Ro'yxatdan o'tish yoki server talab qilinmaydi: birinchi ochilishda demo ma'lumotlar avtomatik yaratiladi va brauzerning `localStorage` xotirasida saqlanadi.

![FitZone boshqaruv paneli](docs/screenshots/dashboard.png)

## Asosiy imkoniyatlar

| Modul | Imkoniyatlar |
|---|---|
| Boshqaruv paneli | Faol mijozlar, oylik tushum, abonementlar va kunlik mashg'ulotlar bo'yicha ko'rsatkichlar; 6 oylik tushum diagrammasi; tugayotgan abonementlar |
| Mijozlar | Qo'shish, tahrirlash, o'chirish, qidirish, holat bo'yicha filtrlash, sahifalash, mijoz kartasi va to'lovlar tarixi |
| Abonementlar | START, STANDART, PREMIUM va ELITE tariflari; abonement sotish, chegirma, to'lovni avtomatik qayd etish, muddatni kuzatish |
| Trenerlar | Trener kartalari, mutaxassislik, tajriba, reyting, mijozlar soni va haftalik bandlik |
| Mashg'ulotlar | Haftalik jadval, kun bo'yicha ko'rinish, trener filtri, guruh sig'imi va davomatni belgilash |
| To'lovlar | Kassa operatsiyalari, to'lov usullari, qidiruv, filtrlar, CSV eksport, kvitansiya va chop etish |
| Hisobotlar | 12 oylik tushum dinamikasi, tariflar taqsimoti, trenerlar bandligi, oylik yakunlar va eksport |
| Sozlamalar | Zal ma'lumotlari, yorug'/qorong'u mavzu, JSON zaxira nusxasi, import va demo ma'lumotlarni tiklash |

## Texnologiyalar

- **HTML5** — semantik va yagona faylli tuzilma;
- **CSS3** — moslashuvchan (responsive) tarmoq, CSS o'zgaruvchilari, qorong'u mavzu;
- **JavaScript (ES6+)** — tashqi kutubxonalarsiz SPA router, holat boshqaruvi, SVG diagrammalar;
- **localStorage** — ma'lumotlarni brauzerda saqlash;
- **GitHub Pages** — statik hosting;
- **GitHub Actions** — CI tekshiruvi.

Tashqi CJK, framework yoki chart kutubxonalari ishlatilmagan. `index.html` fayli internet aloqasisiz ham ochiladi.

## Loyihani lokal ishga tushirish

```bash
git clone https://github.com/Bobur236/sport-zali-boshqaruv-tizimi.git
cd sport-zali-boshqaruv-tizimi
python3 -m http.server 8080
```

Brauzerda `http://localhost:8080` manzilini oching. `index.html` faylini to'g'ridan-to'g'ri ochish ham mumkin.

## Ma'lumotlar bilan ishlash

- Barcha yozuvlar `localStorage` kalitida saqlanadi: `fitzone_db_v1`.
- **Sozlamalar → Ma'lumotlar bazasi** bo'limida JSON zaxira nusxasini yuklab olish, import qilish yoki demo bazani tiklash mumkin.
- Demo baza 20 mijoz, 6 trener, 4 tarif, 18 abonement, 24 haftalik mashg'ulot va 12 oylik to'lov tarixini o'z ichiga oladi.
- Qidiruv oynasi: `Ctrl + K` (`Cmd + K`).

## Loyiha tuzilmasi

```
.
├── index.html                  # bitta faylli ilova (HTML + CSS + JS)
├── README.md
├── LICENSE
├── TEXNIK_TOPSHIRIQ.md          # to'liq texnik topshiriq
├── docs/
│   ├── USER_STORIES.md          # user story va story point baholari
│   ├── SPRINT_PLAN.md           # sprint, backlog va Jira sozlamalari
│   ├── RISK_REGISTER.md         # risk registri
│   ├── COCOMO.md                # COCOMO baholash
│   ├── MLOPS_REJA.md            # MLOps yo'l xaritasi
│   ├── DEFENSE_QA.md            # yakuniy himoya savol-javoblari
│   ├── gantt.png                # Gantt diagrammasi
│   ├── risk-matrix.png          # risk xaritasi
│   ├── burndown.png             # burndown diagrammasi
│   ├── velocity.png             # velocity diagrammasi
│   ├── architecture.png         # arxitektura sxemasi
│   ├── mlops.png                # MLOps quvuri sxemasi
│   └── screenshots/             # ilova va GitHub skrinshotlari
├── hisobotlar/                  # 7 ta laboratoriya hisobi (.docx)
├── scripts/
│   └── check_site.py            # CI tekshiruv skripti
└── .github/
    ├── workflows/ci.yml
    └── pull_request_template.md
```

## Hujjatlar

- [Texnik topshiriq](TEXNIK_TOPSHIRIQ.md)
- [User story va baholash](docs/USER_STORIES.md)
- [Sprint va backlog rejasi](docs/SPRINT_PLAN.md)
- [Risk registri](docs/RISK_REGISTER.md)
- [COCOMO bahosi](docs/COCOMO.md)
- [MLOps rejasi](docs/MLOPS_REJA.md)
- [Himoya uchun savol-javoblar](docs/DEFENSE_QA.md)

## Laboratoriya hisobotlari

Har bir hisobot A4 formatda, Times New Roman 14 shrifti, 1,5 satr oralig'i, chapdan 2 sm va o'ngdan 3 sm chekinish bilan tayyorlangan. Kod fragmentlari Consolas shriftida, rasmlar va jadvallar bilan birga keltirilgan. Har bir hisobot oxirida GitHub havolalari mavjud.

| № | Mavzu | Bet | Fayl |
|---|---|---:|---|
| L1 | Loyiha xartiyasi, GitHub repozitoriysi | 14 | [L1_Loyiha_xartiyasi_va_GitHub.docx](hisobotlar/L1_Loyiha_xartiyasi_va_GitHub.docx) |
| L2 | User story va Planning Poker | 14 | [L2_User_story_va_Planning_Poker.docx](hisobotlar/L2_User_story_va_Planning_Poker.docx) |
| L3 | Sprint, backlog, branch va PR | 13 | [L3_Sprint_backlog_va_Pull_Request.docx](hisobotlar/L3_Sprint_backlog_va_Pull_Request.docx) |
| L4 | Gantt diagrammasi va risk registri | 13 | [L4_Gantt_va_Risk_registri.docx](hisobotlar/L4_Gantt_va_Risk_registri.docx) |
| L5 | Code review va CI pipeline | 14 | [L5_Code_review_va_CI.docx](hisobotlar/L5_Code_review_va_CI.docx) |
| L6 | Sprint retrospektivi va burndown | 13 | [L6_Sprint_retrospektiv_va_Burndown.docx](hisobotlar/L6_Sprint_retrospektiv_va_Burndown.docx) |
| L7 | COCOMO, MLOps va yakuniy himoya | 14 | [L7_COCOMO_MLOps_va_yakuniy_himoya.docx](hisobotlar/L7_COCOMO_MLOps_va_yakuniy_himoya.docx) |

## Muallif

**Qurambayev Bobur Daniyor o'g'li**  
Urganch davlat universiteti, Kompyuter injiniring fakulteti  
KIDT yo'nalishi, masofaviy 236-guruh

Ilmiy rahbar: **Xusainov Shixnazar**

## Litsenziya

Loyiha [MIT](LICENSE) litsenziyasi asosida tarqatiladi. © 2026 Qurambayev Bobur.
