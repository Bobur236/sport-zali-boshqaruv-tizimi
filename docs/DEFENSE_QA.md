# FitZone — yakuniy himoya uchun materiallar

## 1. Himoya tuzilmasi (7–10 daqiqa)

| Vaqt | Qism | Asosiy fikr |
|---:|---|---|
| 0:00–0:50 | Muammo | Excel va daftardagi ma'lumotlar tarqoq, muddatlar o'tib ketadi |
| 0:50–1:40 | Yechim | FitZone — 8 modulli yagona sahifali veb-ilova |
| 1:40–3:00 | Demo | Mijoz → abonement → to'lov → davomat zanjiri |
| 3:00–4:30 | Texnologiya | Bitta HTML, localStorage, SVG diagrammalar, GitHub Pages |
| 4:30–6:00 | Boshqaruv | Charter, 15 story, 2 sprint, 48 SP, Gantt, risklar |
| 6:00–7:30 | Sifat | Review, CI, 11 avtomatik tekshiruv, mobil ko'rinish |
| 7:30–9:00 | Natija | 48/48 SP, CI yashil, demo onlayn, COCOMO tahlili |
| 9:00–10:00 | Savollar | — |

## 2. Demo stsenariysi

1. **Boshqaruv paneli** — 20 mijoz, 15 faol abonement, joriy oy tushumi, 4 ta bugungi mashg'ulot.
2. **Yangi mijoz** — “Dilfuza Karimova” (o'quv demo ismi) qo'shiladi; telefon validatsiyasi ko'rsatiladi.
3. **Abonement sotish** — STANDART tarifi, 10% chegirma; yakuniy summa 1 080 000 so'm; tugash sanasi avtomatik.
4. **Kvitansiya** — to'lov kassada paydo bo'ldi, kvitansiya ochiladi.
5. **Mashg'ulotlar** — chorshanba jadvali, 18:00 boks; davomatda 8/12, sig'im tekshiruvi.
6. **To'lovlar** — yangi to'lov filtrda ko'rinadi, CSV eksport.
7. **Hisobotlar** — 12 oylik tushum, tariflar taqsimoti, trenerlar bandligi.
8. **Mobil ko'rinish** — 390 px ekranda menyu va jadval.
9. **GitHub** — repo, Actions yashil, PR, release, Pages.

## 3. Tez-tez so'raladigan savollar

### 1. Nima uchun backend ishlatilmadi?

1.0 versiyaning maqsadi — kichik zal uchun minimal infratuzilma bilan ishlaydigan demo. `localStorage` ma'lumotni brauzerda saqlaydi, server va domen xarajati yo'q. Kamchiligi — ma'lumot boshqa qurilmada ko'rinmaydi; bu JSON eksport/import va 2.0 versiyadagi backend orqali hal qilinadi.

### 2. Ma'lumotlar xavfsizligi qanday ta'minlangan?

Barcha foydalanuvchi matnlari `h()` funksiyasi orqali HTML-ekranlanadi, tashqi skript yuklanmaydi, tokenlar kodda saqlanmaydi. `localStorage`dagi ma'lumotlar shifrlanmagan — bu demo cheklovi; real tizimda server autentifikatsiyasi va shifrlash kerak.

### 3. Nima uchun bitta HTML fayl?

Topshiriq talabi va portativlik: faylni har qanday kompyuterda ochish, GitHub Pages’ga bir bosishda joylash, offline ishlatish mumkin. Kod bo'limlarga ajratilgan, 2.0 versiyada Vite yoki modul tizimiga ko'chirish oson.

### 4. Abonement tugash sanasi qanday hisoblanadi?

`start + months` sanasidan bir kun ayiriladi. Masalan, 1-dekabrdan 3 oylik abonement 28-fevralda tugaydi (yoki kabisa yilida 29-fevral). Bu qoida `addMonths()` funksiyasida amalga oshirilgan.

### 5. Planning Poker’da eng katta baho qaysi story’ga qo'yildi?

US-06 (abonement sotish), US-10 (haftalik jadval), US-12 (davomat) va US-15 (hisobotlar) — 5 SP. 8 va 13 ballik baholar muhokamadan keyin bo'lingan yoki soddalashtirilgan.

### 6. CI nimalarni tekshiradi?

`scripts/check_site.py` quyidagilarni tekshiradi: fayl mavjudligi va hajmi, HTML tuzilmasi, inline JavaScript sintaksisi (`node --check`), 8 sahifa identifikatori, `localStorage` kaliti, tashqi skriptlar yo'qligi, `data-action` atributlari va muhim matnlar. Natija GitHub Actions’da ko'rinadi.

### 7. COCOMO natijasi nega haqiqiy sarfdan yuqori?

COCOMO barcha funksiyalarni noldan yozishni nazarda tutadi. Bizda modal, jadval va forma komponentlari qayta ishlatilgan, backend yo'q, hosting tayyor. Shuning uchun EAF 0,72 qo'llandi, baribir 5,43 kishi-oy chiqdi; haqiqiy sarf 2,2 kishi-oy.

### 8. Risk registridagi eng xavfli risk qaysi?

R03 — scope creep (16 ball). Har hafta yangi g'oya paydo bo'lishi sprint maqsadini buzadi. Chora: yangi talab faqat backlog’ga yoziladi, sprint qamrovi muzlatiladi.

### 9. Mobil moslashuv qanday tekshirilgan?

Chrome DevTools’da 390×844 va 768×1024 o'lchamlarda; sidebar gamburgerga aylanadi, jadvallar gorizontal scroll bo'ladi, modal oynalar ekran kengligiga moslashadi. Skrinshotlar `docs/screenshots/` papkasida.

### 10. Keyingi reja nima?

2.0: backend (PostgreSQL + FastAPI), administrator va trener rollari, onlayn to'lov, SMS/Telegram eslatma, mijoz kabineti. 2.1: MLOps — churn prognozi va tarif tavsiyasi.

## 4. Himoyadan oldingi checklist

- [x] Demo havolasi ochiladi va ma'lumotlar yuklanadi.
- [x] GitHub Actions oxirgi run yashil.
- [x] Release v1.0 mavjud.
- [x] 7 ta laboratoriya hisoboti tayyor.
- [x] Skrinshotlar yangilangan.
- [x] `Ctrl + K`, `Esc`, mobil menyu ishlaydi.
- [x] Zaxira JSON fayli tayyor.
- [x] Taqdimot 10 daqiqaga sig'adi.

## 5. Foydali havolalar

- Demo: https://bobur236.github.io/sport-zali-boshqaruv-tizimi/
- Repozitoriy: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi
- Actions: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/actions
- Releases: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/releases
- Issues: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/issues
