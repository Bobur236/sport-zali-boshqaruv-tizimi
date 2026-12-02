# FITZONE — SPORT ZALINI BOSHQARISH TIZIMI
## Texnik topshiriq (TT)

| | |
|---|---|
| **Hujjat kodi** | FTZ-TT-2026-01 |
| **Versiya** | 1.0 |
| **Tuzilgan sana** | 2026-yil 7-sentabr |
| **Oxirgi tahrir** | 2026-yil 18-dekabr |
| **Buyurtmachi** | FitZone sport zali (o'quv loyihasi doirasida) |
| **Ijrochi** | Qurambayev Bobur Daniyor o'g'li, Urganch davlat universiteti KIDT yo'nalishi, masofaviy 236-guruh |
| **Mas'ul o'qituvchi** | Xusainov Shixnazar |
| **Platforma** | Veb-ilova (statik hosting, GitHub Pages) |

---

## 1. Umumiy ma'lumot

### 1.1. Loyiha nomi
**FitZone — sport zalini boshqarish tizimi**.

### 1.2. Muammoning qisqacha tavsifi
Kichik va o'rta sport zallarida mijozlar bazasi, abonement muddatlari, mashg'ulot jadvali va kassa operatsiyalari ko'pincha Excel jadvallari, qog'oz daftarlar yoki turli messenger chatlarida yuritiladi. Natijada quyidagi muammolar yuzaga keladi:

- abonement muddati tugayotgan mijozlar o'z vaqtida aniqlanmaydi;
- bir mijoz uchun to'lovlar va abonementlar turli joylarda qayd etilib, hisobot chalkashadi;
- trenerlar bandligi va guruhlardagi bo'sh joylar haqida yagona ma'lumot bo'lmaydi;
- kunlik davomat va kassa yakuni qo'lda hisoblanadi, xatolik ehtimoli yuqori;
- rahbariyat oylik tushum va mijozlar oqimini tez ko'ra olmaydi.

### 1.3. Loyihaning maqsadi
Sport zalining kundalik operatsiyalarini bitta veb-interfeysda yuritish, ma'lumotlarni yagona tizimda saqlash va rahbariyat uchun tezkor ko'rsatkichlarni taqdim etish.

### 1.4. Loyihaning vazifalari
1. Mijozlar bazasini yaratish va ular bo'yicha qidiruv, filtr va kartochka ko'rinishini ta'minlash.
2. Abonement tariflarini shakllantirish, sotish va amal qilish muddatini avtomatik hisoblash.
3. Trenerlar ro'yxati, mutaxassisligi va haftalik bandligini yuritish.
4. Haftalik mashg'ulot jadvalini tuzish va davomatni belgilash.
5. To'lovlarni qayd etish, kvitansiya chiqarish va CSV formatida eksport qilish.
6. Tushum, mijozlar oqimi va tariflar bo'yicha hisobotlarni shakllantirish.
7. Ma'lumotlarni brauzerda saqlash, zaxira nusxasini olish va tiklash.
8. Ilovani GitHub Pages orqali ochiq demo sifatida joylashtirish.

### 1.5. Loyiha doirasi
**Kiradi:**
- administrator uchun yagona foydalanuvchi interfeysi;
- mijozlar, abonementlar, trenerlar, mashg'ulotlar va to'lovlar modullari;
- mahalliy ma'lumotlar bazasi (`localStorage`);
- moslashuvchan dizayn (telefon, planshet, kompyuter);
- statik hosting va CI tekshiruvi.

**Kirmaydi (1.0 versiyada):**
- onlayn to'lov shlyuzlari (Payme, Click);
- SMS yoki Telegram orqali avtomatik eslatmalar;
- mijozlar uchun shaxsiy kabinet va onlayn ro'yxatdan o'tish;
- ko'p filiali tarmoq va rolga asoslangan server autentifikatsiyasi;
- real vaqtda sinxronlashuvchi backend.

Bu cheklovlar keyingi versiyalar uchun yo'l xaritasida ko'rsatilgan.

---

## 2. Foydalanuvchilar va rollar

| Rol | Tavsif | 1.0 versiyadagi huquqlar |
|---|---|---|
| **Administrator** | Zal egasi yoki menejer | Barcha modullarga to'liq kirish, sozlamalarni o'zgartirish, ma'lumotlarni eksport/import qilish |
| **Trener** | Guruh va shaxsiy mashg'ulot olib boruvchi mutaxassis | O'z jadvali va davomatini ko'rish (kelgusi versiyada) |
| **Mijoz** | Zal a'zosi | O'z abonementi va to'lov tarixini ko'rish (kelgusi versiyada) |

Demo versiyada barcha amallar administrator nomidan bajariladi. Rol modeli ma'lumotlar sxemasida hisobga olingan, lekin autentifikatsiya talab qilinmaydi.

---

## 3. Funksional talablar

Talablar MoSCoW usulida ustuvorlashtirilgan: **M** — majburiy, **S** — kerakli, **C** — imkon bo'lsa, **W** — keyingi versiyada.

### 3.1. Mijozlar moduli

| ID | Talab | Ustuvorlik |
|---|---|---|
| FR-01 | Administrator yangi mijoz qo'sha olsin: F.I.Sh., telefon, jinsi, tug'ilgan sana, trener, e-mail, izoh | M |
| FR-02 | Mijoz ma'lumotlarini tahrirlash va o'chirish imkoniyati bo'lsin | M |
| FR-03 | Mijozlarni ism yoki telefon raqami bo'yicha qidirish | M |
| FR-04 | Holat bo'yicha filtrlash: faol, tugayotgan, muddati o'tgan, abonementsiz | M |
| FR-05 | Mijoz kartasida shaxsiy ma'lumotlar, joriy abonement, tashriflar va to'lovlar tarixi ko'rsatilsin | S |
| FR-06 | Ro'yxat sahifalansin (8 yozuvdan) | S |
| FR-07 | Mijozlar ro'yxatini CSV formatida eksport qilish | C |

### 3.2. Abonementlar moduli

| ID | Talab | Ustuvorlik |
|---|---|---|
| FR-08 | To'rtta tarif mavjud bo'lsin: START (1 oy), STANDART (3 oy), PREMIUM (6 oy), ELITE (12 oy) | M |
| FR-09 | Tarif narxi va xususiyatlari ko'rsatilsin | M |
| FR-10 | Mijozga abonement sotishda boshlanish sanasi, chegirma va to'lov usuli kiritilsin | M |
| FR-11 | Abonement tugash sanasi oylar bo'yicha avtomatik hisoblansin | M |
| FR-12 | Sotuv paytida to'lov avtomatik ravishda kassaga yozilsin | M |
| FR-13 | Qolgan kunlar va holat (faol, tugayapti, muddati o'tgan) ko'rsatilsin | M |
| FR-14 | 7 kun ichida tugaydigan abonementlar bo'yicha ogohlantirish chiqarilsin | S |

### 3.3. Trenerlar moduli

| ID | Talab | Ustuvorlik |
|---|---|---|
| FR-15 | Trener qo'shish, tahrirlash va o'chirish | M |
| FR-16 | Mutaxassislik, tajriba, telefon va reyting maydonlari | M |
| FR-17 | Trenerga biriktirilgan mijozlar va haftalik mashg'ulotlar soni ko'rsatilsin | S |
| FR-18 | Trener jadvalini uning kartasidan ochish | C |

### 3.4. Mashg'ulotlar moduli

| ID | Talab | Ustuvorlik |
|---|---|---|
| FR-19 | Haftalik jadvalni kunlar bo'yicha ko'rsatish | M |
| FR-20 | Mashg'ulot qo'shish: nomi, trener, hafta kuni, vaqti, davomiyligi, zal va sig'im | M |
| FR-21 | Mashg'ulotni tahrirlash va o'chirish | M |
| FR-22 | Trener bo'yicha filtrlash | S |
| FR-23 | Guruh davomatini belgilash, sig'imdan oshib ketishni bloklash | M |
| FR-24 | Bandlik foizini vizual ko'rsatish | S |

### 3.5. To'lovlar moduli

| ID | Talab | Ustuvorlik |
|---|---|---|
| FR-25 | To'lovni qo'lda qayd etish: mijoz, summa, sana, usul, tur, izoh | M |
| FR-26 | To'lovlarni sana, suma, mijoz va izoh bo'yicha qidirish | M |
| FR-27 | To'lov usuli va turi bo'yicha filtrlash | M |
| FR-28 | Har bir to'lov uchun kvitansiya ko'rsatish | S |
| FR-29 | To'lovlar ro'yxatini CSV formatida eksport qilish | S |
| FR-30 | Joriy oy tushumi, o'rtacha chek va operatsiyalar sonini ko'rsatish | S |

### 3.6. Hisobotlar va sozlamalar

| ID | Talab | Ustuvorlik |
|---|---|---|
| FR-31 | Oxirgi 12 oylik tushum dinamikasi (chiziqli diagramma) | S |
| FR-32 | Tariflar bo'yicha sotuvlar taqsimoti (donut diagramma) | S |
| FR-33 | Trenerlar bandligi va oylik yakunlar jadvali | S |
| FR-34 | Zal nomi, manzili, telefoni va ish vaqtini tahrirlash | M |
| FR-35 | Yorug' va qorong'u mavzu o'rtasida almashish | C |
| FR-36 | JSON zaxira nusxasini yuklab olish va import qilish | S |
| FR-37 | Demo ma'lumotlarni boshlang'ich holatga qaytarish | S |
| FR-38 | `Ctrl + K` orqali mijoz, trener va sahifalarni tezkor qidirish | C |

---

## 4. Nofunksional talablar

| ID | Talab | Mezon |
|---|---|---|
| NFR-01 | **Ishlash tezligi** | 20–50 mijoz va 500 tagacha to'lovda sahifa 1 soniyadan tez ochilishi; barcha amallar brauzerda bajarilishi |
| NFR-02 | **Moslik** | Chrome 110+, Edge 110+, Firefox 110+, Safari 16+; 360 px dan 1920 px gacha ekranlar |
| NFR-03 | **Ishonchlilik** | Ma'lumotlar har bir o'zgarishdan keyin `localStorage`ga yozilishi; JSON zaxira nusxasi mavjudligi |
| NFR-04 | **Xavfsizlik** | Barcha foydalanuvchi kiritgan matn HTML-ekranlashdan (`escape`) o'tishi; tashqi skriptlar yuklanmasligi; token yoki parol saqlanmasligi |
| NFR-05 | **Foydalanish qulayligi** | Interfeys o'zbek tilida; asosiy amallar 3 ta bosishdan oshmasligi; klaviatura bilan boshqarish |
| NFR-06 | **Dizayn** | Yagona rang tizimi, 8 px tarmoq, kontrast WCAG AA darajasida, mobil menyu |
| NFR-07 | **Xizmat ko'rsatish** | Kod bitta `index.html` faylida, izohlar va bo'limlarga ajratilgan holda; yangi modul qo'shish uchun alohida build talab qilinmasligi |
| NFR-08 | **Litsenziya** | MIT litsenziyasi, tashqi kutubxonalarsiz |
| NFR-09 | **CI** | Har bir push va pull requestda sintaksis, majburiy elementlar va havolalar tekshirilishi |
| NFR-10 | **Kirish imkoniyati** | `aria-label`, `aria-modal`, `role="dialog"`, focus holati va `Esc` bilan yopish |

---

## 5. Ma'lumotlar modeli

### 5.1. Asosiy obyektlar

```text
Client (Mijoz)
  id, name, phone, email, gender, birthDate, trainerId,
  joinDate, lastVisit, visits, note, active

Trainer (Trener)
  id, name, specialty, phone, experience, rating

Plan (Tarif)
  id, name, months, price, color, features[], popular

Subscription (Abonement)
  id, clientId, planId, start, end, price, status

Payment (To'lov)
  id, clientId, subscriptionId, amount, date, method, type, note

Session (Mashg'ulot)
  id, title, trainerId, weekday, time, duration, room, capacity, participants[]

Gym (Sozlamalar)
  name, address, phone, email, hours
```

### 5.2. Bog'lanishlar

- Bitta mijozda bir nechta abonement bo'lishi mumkin (yangilash holati).
- Har bir abonement bitta tarifga va bitta mijozga tegishli.
- To'lov ixtiyoriy ravishda abonement bilan bog'lanadi.
- Har bir mashg'ulot bitta trenerga biriktiriladi va bir nechta mijozni qamrab oladi.
- Trener o'chirilganda mijoz va mashg'ulotlardagi `trainerId` bo'shatiladi.

### 5.3. Saqlash
Ma'lumotlar JSON ko'rinishida `localStorage`dagi `fitzone_db_v1` kalitida saqlanadi. Har bir CRUD amalidan so'ng `saveDB()` chaqiriladi. Zaxira nusxa fayl nomi: `fitzone-zaxira.json`.

---

## 6. Interfeys talablari

### 6.1. Sahifalar
1. Boshqaruv paneli (KPI, diagrammalar, bugungi jadval, oxirgi to'lovlar).
2. Mijozlar (jadval, qidiruv, filtr, sahifalash, modal kartochka).
3. Abonementlar (tarif kartalari, sotuv modali, abonementlar jadvali).
4. Trenerlar (kartalar, bandlik, jadvalga o'tish).
5. Mashg'ulotlar (haftalik kunlar, guruh kartalari, davomat).
6. To'lovlar (KPI, filtrlar, jadval, kvitansiya).
7. Hisobotlar (diagrammalar, oylik yakunlar).
8. Sozlamalar (zal ma'lumotlari, mavzu, ma'lumotlar bazasi).

### 6.2. Vizual uslub
- Asosiy fon: iliq och kulrang (`#f2f3ee`);
- Sidebar: deyarli qora (`#111511`), faol band uchun limon rang (`#c9f24a`);
- Kartalar: oq, 18 px radius, yengil soya;
- Shrift: Noto Sans / Segoe UI, sarlavhalar 700–800 og'irlikda;
- Raqamlar: vergul o'rniga bo'sh joy bilan mingliklar (`1 200 000 so'm`).

### 6.3. Adaptivlik
- 1180 px dan past: KPI va kartalar ikki ustunga;
- 1000 px dan past: sidebar yashirin, gamburger menyu;
- 760 px dan past: jadvallar gorizontal scroll, modal oynalar to'liq kenglikda;
- 480 px dan past: KPI kartalari bir ustunda.

---

## 7. Cheklovlar va taxminlar

1. Tizim serverga ega emas; ma'lumotlar faqat shu brauzerda saqlanadi.
2. Brauzer xotirasi tozalansa yoki boshqa qurilmada ochilsa, ma'lumotlar ko'rinmaydi — JSON import orqali tiklanadi.
3. Bir vaqtning o'zida bir nechta foydalanuvchi ishlashi uchun backend va autentifikatsiya talab etiladi (2.0 versiya).
4. Demo ma'lumotlar o'quv maqsadida generatsiya qilingan, real shaxslarga tegishli emas.
5. GitHub Pages statik hosting bo'lgani uchun server tomonda maxfiy kalitlar saqlanmaydi.

---

## 8. Qabul qilish mezonlari

Loyiha quyidagi shartlar bajarilganda qabul qilingan hisoblanadi:

- [x] Barcha 8 sahifa ochiladi va ular o'rtasida navigatsiya ishlaydi.
- [x] Mijoz, trener, mashg'ulot va to'lovlarni qo'shish/tahrirlash/o'chirish ishlaydi.
- [x] Abonement sotilganda tugash sanasi va to'lov avtomatik yaratiladi.
- [x] Qidiruv, filtr va sahifalash natijalari to'g'ri yangilanadi.
- [x] Dashboard va hisobot diagrammalari real ma'lumotlardan hisoblanadi.
- [x] Davomat sig'imdan oshmaydi.
- [x] JSON eksport/import va demo tiklash ishlaydi.
- [x] Mobil ko'rinish 360 px ekranda buzilmaydi.
- [x] `index.html` tashqi resurslarsiz ochiladi.
- [x] GitHub Actions CI yashil holatda.
- [x] GitHub Pages demo havolasi ochiladi.

---

## 9. Yetkazib berish rejasi

| Bosqich | Muddat | Natija |
|---|---|---|
| Loyiha xartiyasi va repo | 07–13.09.2026 | GitHub repozitoriysi, README, litsenziya |
| User story va backlog | 14–20.09.2026 | 15 ta story, baholar, sprint rejasi |
| Sprint 1 | 21.09–04.10.2026 | Mijozlar, abonementlar, dashboard MVP |
| Gantt va risk registri | 05–11.10.2026 | Reja, risklar, zaxira choralar |
| Sprint 2 | 12–25.10.2026 | Trenerlar, mashg'ulotlar, to'lovlar, hisobotlar |
| Code review va CI | 26.10–08.11.2026 | PR, review, Actions pipeline |
| Retro va barqarorlashtirish | 09–22.11.2026 | Burndown, velocity, tuzatishlar |
| COCOMO, MLOps, himoya | 23.11–18.12.2026 | Yakuniy hisobot, release v1.0, demo |

---

## 10. Ilova: atamalar

| Atama | Izoh |
|---|---|
| **KPI** | Asosiy samaradorlik ko'rsatkichi |
| **CRUD** | Create, Read, Update, Delete — yaratish, o'qish, yangilash, o'chirish |
| **SPA** | Single Page Application — bitta sahifali ilova |
| **localStorage** | Brauzerdagi doimiy kalit-qiymat xotirasi |
| **CI** | Continuous Integration — avtomatik tekshiruv |
| **MoSCoW** | Must, Should, Could, Won't — talablarni ustuvorlashtirish usuli |
| **Burndown** | Sprintdagi qolgan ish hajmining kunlar bo'yicha grafigi |

---

**Hujjat tayyorlandi:** Qurambayev Bobur Daniyor o'g'li, 2026-yil dekabr.
