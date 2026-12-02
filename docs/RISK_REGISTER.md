# FitZone — risk registri

L4 laboratoriya ishi doirasida tuzilgan risk registri. Baholash ehtimollik (P) va ta'sir (I) bo'yicha 1–5 shkalada olib borilgan, risk balli `P × I` formula bilan hisoblangan.

## 1. Baholash shkalasi

| Ball | Ehtimollik (P) | Ta'sir (I) |
|---:|---|---|
| 1 | Judayam past | Deyarli sezilmaydi |
| 2 | Past | Kichik qayta ishlash |
| 3 | O'rtacha | Sprint maqsadiga ta'sir qiladi |
| 4 | Yuqori | Bir sprint kechikish |
| 5 | Judayam yuqori | Loyiha to'xtaydi yoki demo bo'lmaydi |

**Risk darajasi:** 1–4 — past (yashil), 5–9 — o'rtacha (sariq), 10–16 — yuqori (to'q sariq), 17–25 — kritik (qizil).

## 2. Risk registri

| ID | Risk | Kategoriya | P | I | Ball | Strategiya | Egasi | Holat |
|---|---|---|---|---:|---:|---:|---|---|---|
| R01 | Brauzer xotirasi tozalanishi yoki boshqa qurilmada ochilishi natijasida ma'lumot yo'qolishi | Texnik | 3 | 5 | 15 | **Kamaytirish:** har amaldan keyin `saveDB()`, JSON eksport/import, ogohlantirish matni | Bobur | Kuzatilmoqda |
| R02 | Turli brauzerlarda CSS yoki SVG ko'rinishining farq qilishi | Texnik | 3 | 3 | 9 | **Kamaytirish:** Chrome, Firefox, Edge’da qo'lda test; standart CSS | Bobur | Yopilgan |
| R03 | Scope creep — “yana bitta funksiya” qo'shilib sprint hajmining oshishi | Tashkiliy | 4 | 4 | 16 | **Oldini olish:** MoSCoW va sprint maqsadi; yangi talab backlog’ga | Mentor | Kuzatilmoqda |
| R04 | Hisobot va himoya muddatiga ulgurmaslik | Tashkiliy | 3 | 5 | 15 | **Kamaytirish:** haftalik nazorat, 10% zaxira vaqt, prioritetni qayta ko'rish | Bobur | Kuzatilmoqda |
| R05 | GitHub Pages’ning kechikishi yoki birinchi deploy xatosi | Tashqi | 3 | 3 | 9 | **Rejalashtirish:** 24 soat oldin deploy, zaxira sifatida lokal demo | Bobur | Yopilgan |
| R06 | Bitta HTML fayl hajmining o'sishi va sekin ochilishi | Texnik | 2 | 3 | 6 | **Kamaytirish:** tashqi kutubxonalarsiz kod, 200 KB chegarasi | Bobur | Kuzatilmoqda |
| R07 | Foydalanuvchi kiritgan matn orqali XSS | Xavfsizlik | 2 | 4 | 8 | **Oldini olish:** barcha matnlar `h()` funksiyasi bilan ekranlanadi | Bobur | Yopilgan |
| R08 | GitHub tokenining repozitoriy yoki hujjatga tushib qolishi | Xavfsizlik | 2 | 5 | 10 | **Oldini olish:** token faqat muhit o'zgaruvchisida, `.gitignore`, keyin revoke | Bobur | Yopilgan |
| R09 | Ma'lumotlar modelining kech o'zgarishi (to'lov va abonement bog'liqligi) | Texnik | 3 | 4 | 12 | **Kamaytirish:** sprint 1 oxirida modelni muzlatish, migratsiya skripti | Bobur | Yopilgan |
| R10 | Review uchun ikkinchi ishtirokchining vaqtida bo'lmasligi | Tashkiliy | 3 | 4 | 12 | **Rejalashtirish:** review uchun 48 soat zaxira, checklist | Mentor | Kuzatilmoqda |
| R11 | Demo ma'lumotlarning haqiqiy hayotga o'xshamasligi | Sifat | 2 | 3 | 6 | **Kamaytirish:** 12 oylik to'lov tarixi, real narxlar, o'zbek ismlari | Bobur | Yopilgan |
| R12 | CI’ning noto'g'ri ishlashi yoki soxta xato berishi | Texnik | 2 | 2 | 4 | **Qabul qilish:** lokal `python scripts/check_site.py` | Bobur | Yopilgan |

## 3. Yuqori risklar bo'yicha chora-tadbirlar

### R03 — Scope creep (16 ball)

**Sabab:** o'quv loyihasida har hafta yangi g'oya paydo bo'ladi (SMS eslatma, onlayn to'lov, mobil ilova).  
**Chora:** har bir yangi talab avval backlog’ga yoziladi va faqat sprint planning’da ko'rib chiqiladi. Sprint 1 va 2 qamrovi muzlatilgan. 1.0 versiyaga kirmaydigan funksiyalar “Won’t” ustuniga o'tkazilgan.  
**Nazorat:** har hafta backlogdagi o'zgarishlar soni 3 tadan oshmasligi.

### R01 — Ma'lumot yo'qolishi (15 ball)

**Sabab:** `localStorage` brauzerga bog'liq; tozalash, inkognito rejim yoki boshqa qurilma ma'lumotni yo'qotadi.  
**Chora:** har bir CRUD amalidan keyin sinxron saqlash; sozlamalarda JSON eksport/import; foydalanuvchiga “ma'lumot brauzerda saqlanadi” degan ogohlantirish.  
**Zaxira:** demo ma'lumotlarni tiklash tugmasi.

### R04 — Muddat (15 ball)

**Sabab:** loyiha bir vaqtning o'zida o'qish va boshqa fanlar bilan olib boriladi.  
**Chora:** har hafta 3 ta asosiy vazifa, 10% vaqt zaxirasi; sprint oxirida bajarilmagan ish keyingi sprintga o'tkaziladi, lekin release sanasi o'zgarmaydi.  
**Nazorat:** Gantt diagrammasi va burndown har hafta yangilanadi.

### R09 — Model o'zgarishi (12 ball)

**Sabab:** abonement va to'lov o'rtasidagi bog'liqlik boshida NoSQL uslubida erkin edi; hisobotlar uchun `subscriptionId` kerak bo'ldi.  
**Chora:** 3-sprint boshida model muzlatildi; eski demo ma'lumotlar qayta generatsiya qilindi; `meta.version` maydoni qo'shildi.

### R10 — Review kechikishi (12 ball)

**Sabab:** review qiluvchi guruhdoshining darsi va imtihonlari.  
**Chora:** PR 400 satrdan oshmaydi, review checklist oldindan beriladi, 48 soat zaxira. Blok bo'lsa, mentor yoki ikkinchi guruhdosh jalb qilinadi.

## 4. Risk zaxirasi

- **Vaqt zaxirasi:** 14 haftalik rejadan 1,5 hafta (10%).
- **Byudjet zaxirasi:** 15 mln so'mdan 1,5 mln so'm.
- **Texnik zaxira:** `index.html`ning oxirgi barqaror nusxasi `release` branch’ida saqlanadi.

## 5. Monitoring

| Chastota | Amal | Mas'ul |
|---|---|---|
| Har sprint boshida | Registrni qayta ko'rib chiqish | Bobur |
| Har hafta | Yuqori risklar holatini yangilash | Bobur |
| Har release oldidan | Yopilgan risklarni tasdiqlash | Mentor |
| Har oyda | Yangi risklarni qo'shish | Bobur |

## 6. Risk xaritasi

![Risk xaritasi](risk-matrix.png)

*5×5 ehtimollik-ta'sir matritsasi. R03, R01, R04, R09 va R10 yuqori zonada joylashgan.*

## 7. Havolalar

- Repozitoriy: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi
- Risk registri: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/blob/main/docs/RISK_REGISTER.md
- Gantt diagrammasi: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/blob/main/docs/gantt.png
- Demo: https://bobur236.github.io/sport-zali-boshqaruv-tizimi/
