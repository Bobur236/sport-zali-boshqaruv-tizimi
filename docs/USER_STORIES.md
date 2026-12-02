# FitZone — user story va baholash

Hujjat “Loyihalarni boshqarish” fanining L2 laboratoriya ishi doirasida tayyorlandi. Unda mahsulot epiklari, user story’lar, qabul qilish mezonlari va Planning Poker natijalari keltirilgan.

## 1. Mahsulot vizyoni

> Sport zal administratori mijozlar, abonementlar, trenerlar, mashg'ulotlar va to'lovlar haqidagi barcha ma'lumotni bitta ekranda ko'radi, muddati tugayotgan abonementlarni o'z vaqtida aniqlaydi va kunlik kassa hisobotini bir necha soniyada oladi.

## 2. Persona va rollar

| Persona | Maqsadi | Og'riqli nuqtasi |
|---|---|---|
| **Administrator (asosiy)** | Zalning kundalik ishini boshqarish | Ma'lumotlar Excel, daftar va messenjerlarda tarqoq |
| **Trener** | O'z guruhi va davomatini bilish | Jadval o'zgarishlarini kech eshitadi |
| **Zal egasi** | Tushum va mijozlar oqimini kuzatish | Oylik hisobotni qo'lda yig'ish kerak |

## 3. Epiklar

| Epik | Nomi | Story ID |
|---|---|---|
| E1 | Mijozlar bazasi | US-01 – US-04 |
| E2 | Abonementlar | US-05 – US-07 |
| E3 | Trenerlar | US-08 – US-09 |
| E4 | Mashg'ulotlar va davomat | US-10 – US-12 |
| E5 | To'lovlar | US-13 – US-14 |
| E6 | Tahlil va hisobotlar | US-15 |

## 4. User story’lar

Baholash Fibonacci shkalasida (1, 2, 3, 5, 8, 13) o'tkazildi. Ustuvorlik MoSCoW bo'yicha: M — majburiy, S — kerakli, C — imkon bo'lsa.

| ID | User story | Ustuvorlik | SP | Sprint | Holat |
|---|---|---|---:|---|---|
| US-01 | Administrator sifatida yangi mijozni ism, telefon va trener bilan qo'shmoqchiman, shunda baza to'liq shakllanadi | M | 3 | 1 | Done |
| US-02 | Administrator sifatida mijozlarni ism yoki telefon bo'yicha qidirmoqchiman, shunda 20–50 kishi ichidan keraklisini tez topaman | M | 3 | 1 | Done |
| US-03 | Administrator sifatida mijoz kartasida abonement va to'lovlar tarixini ko'rmoqchiman, shunda bitta ekranda to'liq manzara bo'ladi | M | 3 | 1 | Done |
| US-04 | Administrator sifatida mijoz ma'lumotlarini tahrirlash va o'chirishni xohlayman, shunda xato yozuvlar bazani ifloslantirmaydi | M | 2 | 1 | Done |
| US-05 | Administrator sifatida to'rtta tarifni narxi va imtiyozlari bilan ko'rmoqchiman, shunda mijozga to'g'ri taklif bera olaman | M | 2 | 1 | Done |
| US-06 | Administrator sifatida mijozga abonement sotmoqchiman, shunda tugash sanasi va to'lov avtomatik hisoblanadi | M | 5 | 1 | Done |
| US-07 | Administrator sifatida 7 kun ichida tugaydigan abonementlarni ko'rmoqchiman, shunda mijozni o'z vaqtida ogohlantiraman | M | 2 | 1 | Done |
| US-08 | Administrator sifatida trenerlar ro'yxatini mutaxassislik va bandlik bilan ko'rmoqchiman, shunda yuklamani taqsimlay olaman | S | 3 | 2 | Done |
| US-09 | Administrator sifatida yangi trener qo'shmoqchiman, shunda yangi mutaxassis jadvalga kiritiladi | S | 2 | 2 | Done |
| US-10 | Administrator sifatida haftalik mashg'ulot jadvalini kunlar bo'yicha ko'rmoqchiman, shunda zal bandligini rejalashtiraman | M | 5 | 2 | Done |
| US-11 | Administrator sifatida guruh mashg'ulotini qo'shish va tahrirlashni xohlayman, shunda jadval o'zgarishlari darhol aks etadi | M | 3 | 2 | Done |
| US-12 | Administrator sifatida mashg'ulot davomatini belgilamoqchiman, shunda guruhdagi haqiqiy qatnashuvchilar soni ma'lum bo'ladi | M | 5 | 2 | Done |
| US-13 | Administrator sifatida kassa to'lovini qayd etmoqchiman, shunda naqd, karta va o'tkazma alohida ko'rinadi | M | 3 | 2 | Done |
| US-14 | Administrator sifatida to'lov kvitansiyasini ochmoqchiman, shunda mijozga tasdiq hujjatini ko'rsata olaman | S | 2 | 2 | Done |
| US-15 | Zal egasi sifatida tushum dinamikasi, tariflar taqsimoti va trenerlar bandligi hisobotini ko'rmoqchiman, shunda qarorlarni ma'lumot asosida qabul qilaman | S | 5 | 2 | Done |

**Jami:** 48 story point.

## 5. Qabul qilish mezonlari (Gherkin)

### US-01 — Mijoz qo'shish

```gherkin
Feature: Yangi mijoz qo'shish

  Scenario: Majburiy maydonlar to'g'ri to'ldirilgan
    Given administrator "Yangi mijoz" tugmasini bosadi
    When ism "Aziz Rahimov" va telefon "+998 90 111 22 33" kiritiladi
    And "Saqlash" bosiladi
    Then ro'yxatda yangi mijoz paydo bo'ladi
    And muvaffaqiyat xabari ko'rsatiladi

  Scenario: Telefon raqami noto'g'ri
    Given administrator mijoz formasini ochadi
    When 9 tadan kam raqam kiritiladi
    Then "Telefon raqamini to'liq kiriting" xatosi ko'rsatiladi
    And yozuv saqlanmaydi
```

### US-06 — Abonement sotish

```gherkin
Feature: Abonement sotish

  Scenario: STANDART tarifini 10% chegirma bilan sotish
    Given mijoz "Madina Tursunova" tanlangan
    And tarif "STANDART" (3 oy, 1 200 000 so'm)
    And chegirma 10%
    When "Sotish va to'lov" bosiladi
    Then yakuniy summa 1 080 000 so'm bo'ladi
    And tugash sanasi boshlanish sanasidan 3 oy oldin bir kun kam qilib hisoblanadi
    And kassada "Abonement" turidagi to'lov paydo bo'ladi
    And kvitansiya oynasi ochiladi
```

### US-12 — Davomat

```gherkin
Feature: Guruh davomati

  Scenario: Sig'imdan ortiq kishi belgilanadi
    Given mashg'ulot sig'imi 12 kishi
    When administrator 13 kishini belgilaydi
    Then "Sig'im yetarli emas" xatosi chiqadi
    And ma'lumot saqlanmaydi

  Scenario: Davomat muvaffaqiyatli saqlanadi
    Given mashg'ulot sig'imi 16 kishi
    When 10 kishi belgilanadi
    Then bandlik 10/16 ko'rinishida yangilanadi
```

## 6. Planning Poker sessiyasi

Sessiya 2026-yil 15-sentabrda o'tkazildi. Ishtirokchilar: product owner (talaba), developer (talaba), tester (guruhdoshi) va mentor (o'qituvchi). Har bir story avval 2 daqiqa muhokama qilindi, so'ng barcha bir vaqtda kartani ko'rsatdi.

| Raund | Story | Dastlabki kartalar | Muhokama | Yakuniy SP |
|---|---|---|---:|---:|
| 1 | US-01 Mijoz qo'shish | 2, 3, 3, 5 | Validatsiya va trener tanlash qo'shildi | 3 |
| 2 | US-02 Qidiruv | 2, 3, 3, 5 | Telefon formatini normalizatsiya qilish kerak | 3 |
| 3 | US-06 Abonement sotish | 5, 8, 8, 13 | To'lov va kvitansiya avtomatik yaratiladi; 13 ga cho'zilmasin | 5 |
| 4 | US-10 Haftalik jadval | 3, 5, 8, 8 | Kun tablari va filtr birga | 5 |
| 5 | US-12 Davomat | 5, 5, 8, 13 | Sig'im tekshiruvi va 20 kishilik ro'yxat | 5 |
| 6 | US-15 Hisobotlar | 8, 8, 13, 13 | Ikki diagramma va jadval; 8 dan oshmaydi | 5 |

**Muhokama natijasi:** US-15 dastlab 8 ball bilan baholangan, ammo hisobotlarni uch qismga bo'lish (diagrammalar, jadval, eksport) taklif qilindi. Birinchi versiyada faqat diagrammalar va jadval qoldirilib, eksport keyingi versiyaga o'tkazildi. Shu sababli baho 5 ga tushdi.

## 7. INVEST tekshiruvi

| Mezon | US-06 misolida |
|---|---|
| **Independent** | Abonement sotish mijoz mavjudligiga bog'liq, lekin mustaqil test qilinadi |
| **Negotiable** | Chegirma foizi va to'lov usuli biznes qoidasi sifatida kelishiladi |
| **Valuable** | Har bir sotuv darhol kassa va mijoz kartasida aks etadi |
| **Estimable** | Forma, hisob-kitob va to'lov uchun 5 SP |
| **Small** | Ikki haftalik sprintga sig'adi |
| **Testable** | Tugash sanasi, summa va to'lov yozuvi tekshiriladi |

## 8. Definition of Ready va Definition of Done

**Definition of Ready:**
- story uchun qabul qilish mezonlari yozilgan;
- dizayn eskizi yoki mavjud komponent aniqlangan;
- bog'liq ma'lumotlar modeli ma'lum;
- baho Planning Poker’da qo'yilgan.

**Definition of Done:**
- kod `main`ga merge qilingan va CI yashil;
- qo'lda stsenariy bo'yicha tekshirilgan;
- mobil ko'rinish buzilmagan;
- README yoki hujjat yangilangan;
- review kamida bitta izoh bilan yakunlangan.

## 9. GitHub’da aks ettirish

Har bir story GitHub Issue sifatida quyidagi formatda yaratildi:

```text
Sarlavha: [US-06] Abonement sotish
Labels: type: story, module: subscriptions, priority: must, sp: 5
Milestone: Sprint 1
Body: user story, acceptance criteria, dizayn havolasi
```

Issue’lar `Sprint 1` va `Sprint 2` milestone’lariga taqsimlandi. Bu Jira’dagi “Story” va “Sprint” maydonlarining soddalashtirilgan ekvivalenti bo'lib, labaratoriya davomida backlog va sprint holatini kuzatish imkonini berdi.

## 10. Havolalar

- Repozitoriy: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi
- Issue’lar: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/issues
- Sprint 1 milestone: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/milestone/1
- Sprint 2 milestone: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/milestone/2
