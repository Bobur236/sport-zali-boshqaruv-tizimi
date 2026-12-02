# FitZone — sprint va backlog rejasi

Bu hujjat L3 laboratoriya ishi (Jira’da sprint va backlog sozlash, Git branch va Pull Request amaliyoti) uchun tayyorlangan. Unda Jira konfiguratsiyasi, unga mos GitHub Issues/Milestones tuzilmasi, sprint qamrovi va branch strategiyasi keltirilgan.

## 1. Mahsulot backlog’i

Backlog 6 epik va 15 user story’dan iborat. Umumiy hajm — **48 story point**. Prioritetlar MoSCoW bo'yicha belgilangan.

| Epik | Story soni | SP | Sprint |
|---|---:|---:|---|
| E1 Mijozlar bazasi | 4 | 11 | Sprint 1–2 |
| E2 Abonementlar | 3 | 9 | Sprint 1 |
| E3 Trenerlar | 2 | 5 | Sprint 2 |
| E4 Mashg'ulotlar | 3 | 13 | Sprint 2 |
| E5 To'lovlar | 2 | 5 | Sprint 2 |
| E6 Hisobotlar | 1 | 5 | Sprint 2 |
| **Jami** | **15** | **48** | |

## 2. Jira’da loyihani sozlash

### 2.1. Loyiha parametrlari

| Parametr | Qiymat |
|---|---|
| Mahsulot | FitZone Gym Management |
| Jira loyiha kaliti | `FTZ` |
| Shablon | Scrum |
| Loyiha rahbari | Qurambayev Bobur |
| Standart sprint davomiyligi | 2 hafta |
| Story Point maydoni | `Story Points` (number) |
| Sprint maydoni | `Sprint` |
| Epik maydoni | `Epic Link` |
| Board filtri | `project = FTZ AND type in (Story, Task, Bug)` |

### 2.2. Ish oqimi (workflow)

```text
Backlog → Selected for Sprint → In Progress → Code Review → QA → Done
```

| Ustun | Kirish sharti | Chiqish sharti |
|---|---|---|
| Backlog | Story yozilgan | Sprintga tanlangan |
| Selected | Sprint maqsadiga mos | Mas'ul tayinlangan |
| In Progress | Branch ochilgan | PR ochilgan |
| Code Review | CI yashil | Kamida 1 review |
| QA | Review tugagan | Qabul mezonlari tekshirilgan |
| Done | DoD bajarilgan | `main`ga merge |

### 2.3. Jira maydonlari va GitHub ekvivalenti

| Jira | GitHub’dagi ekvivalent |
|---|---|
| Project `FTZ` | Repository `sport-zali-boshqaruv-tizimi` |
| Epic | `epic:*` label |
| Issue type Story | `type: story` label |
| Story Points | `sp: N` label + issue body |
| Sprint | Milestone (`Sprint 1`, `Sprint 2`) |
| Board columns | Issue holati va PR holati |
| Fix Version | Release `v1.0` |
| Assignee | Repository egasi |

> **Izoh.** Universitet muhitida Jira Cloud’ga korporativ kirish imkoni cheklangani uchun sprint va backlog GitHub Issues + Milestones’da yuritildi. Yuqoridagi jadval Jira sozlamalarini aynan takrorlaydi va kerak bo'lganda ularni ko'chirish imkonini beradi.

## 3. Sprint 1

**Muddat:** 2026-yil 21-sentabr – 4-oktabr (10 ish kuni)  
**Sprint maqsadi:** administrator birinchi marta mijoz qo'shib, unga abonement sotishi va tugayotgan abonementlarni ko'rishi mumkin bo'lsin.  
**Sig'im:** 20 story point (1 developer, 2 hafta).

| ID | Story | SP | Mas'ul | Holat |
|---|---|---:|---|---|
| US-01 | Mijoz qo'shish | 3 | Bobur | Done |
| US-02 | Mijozlarni qidirish | 3 | Bobur | Done |
| US-03 | Mijoz kartasi | 3 | Bobur | Done |
| US-04 | Mijozni tahrirlash/o'chirish | 2 | Bobur | Done |
| US-05 | Tarif kartalari | 2 | Bobur | Done |
| US-06 | Abonement sotish | 5 | Bobur | Done |
| US-07 | Tugayotgan abonementlar | 2 | Bobur | Done |
| | **Jami** | **20** | | |

**Sprint 1 natijasi:** reja to'liq bajarildi, 20/20 SP. Demo 4-oktabrda o'tkazildi.

### 3.1. Sprint 1 acceptance snapshot

- Mijozlar jadvali 8 tadan sahifalanadi.
- Har bir mijoz kartasida abonement va to'lov tarixi ko'rinadi.
- Abonement sotilganda `start + months - 1 kun` qoidasi ishlaydi.
- Dashboard’da 7 kunlik ogohlantirish ro'yxati chiqadi.

## 4. Sprint 2

**Muddat:** 2026-yil 12–25-oktabr (10 ish kuni)  
**Sprint maqsadi:** trenerlar, haftalik jadval, davomat, to'lovlar va hisobotlarni ishga tushirish.  
**Sig'im:** 28 story point.

| ID | Story | SP | Mas'ul | Holat |
|---|---|---:|---|---|
| US-08 | Trenerlar kartalari | 3 | Bobur | Done |
| US-09 | Trener qo'shish/tahrirlash | 2 | Bobur | Done |
| US-10 | Haftalik jadval | 5 | Bobur | Done |
| US-11 | Mashg'ulot CRUD | 3 | Bobur | Done |
| US-12 | Davomat | 5 | Bobur | Done |
| US-13 | To'lovlarni qayd etish | 3 | Bobur | Done |
| US-14 | Kvitansiya | 2 | Bobur | Done |
| US-15 | Hisobotlar | 5 | Bobur | Done |
| | **Jami** | **28** | | |

**Sprint 2 natijasi:** 28/28 SP bajarildi. Release `v1.0` 25-oktabrda yopildi.

## 5. Backlog prioritetlash

| Prioritet | Story’lar | Izoh |
|---|---|---|
| Must | US-01, 02, 04, 05, 06, 07, 10, 11, 12, 13 | Busiz tizim asosiy vazifani bajarmaydi |
| Should | US-03, 08, 09, 14, 15 | Qiymat qo'shadi, lekin kechiktirish mumkin |
| Could | CSV eksport, `Ctrl+K` qidiruv, qorong'u mavzu | 1.1 versiyaga o'tkazildi (amalda qo'shildi) |
| Won’t (1.0) | Onlayn to'lov, SMS eslatma, mobil ilova | 2.0 yo'l xaritasida |

## 6. Definition of Done

1. Kod `main` branch’iga merge qilingan.
2. GitHub Actions CI yashil.
3. Qabul qilish mezonlari qo'lda tekshirilgan.
4. Mobil ko'rinish (390 px) tekshirilgan.
5. Yangi funksiya README yoki tegishli hujjatda aks etgan.
6. Pull Request’da kamida bitta review izohi hal qilingan.
7. Demo ma'lumotlarda regressiya yo'q.

## 7. Git branch strategiyasi

```text
main
 ├── feature/kvitansiya-chop-etish
 ├── feature/ci-pipeline
 └── docs/laboratoriya-hisobotlari
```

| Branch | Maqsad | Merge usuli |
|---|---|---|
| `main` | Barqaror, demo uchun tayyor kod | Himoyalangan |
| `feature/*` | Yangi funksiya yoki tuzatish | Squash merge |
| `docs/*` | Hujjat va diagrammalar | Squash merge |

### 7.1. Commit xabarlari (Conventional Commits)

```text
feat: kvitansiyani chop etish imkoniyati qo'shildi
fix: abonement tugash sanasi hisoblash tuzatildi
docs: L4 gantt va risk registri qo'shildi
ci: sayt tekshiruv skripti qo'shildi
```

### 7.2. Branch ochish va PR yuborish

```bash
git checkout main
git pull origin main
git checkout -b feature/kvitansiya-chop-etish

# o'zgartirishlar
git add index.html
git commit -m "feat: kvitansiyani chop etish"
git push -u origin feature/kvitansiya-chop-etish
```

GitHub’da Pull Request ochiladi. PR tavsifida quyidagilar bo'lishi shart:

- nima o'zgargani;
- qaysi user story bilan bog'liqligi;
- qanday tekshirilgani;
- skrinshot yoki demo havolasi.

## 8. Pull Request qoidalari

- PR hajmi 400 satrdan oshmasligi tavsiya etiladi.
- Har bir PR bitta story yoki bitta infratuzilma o'zgarishiga bag'ishlanadi.
- `main`ga to'g'ridan-to'g'ri push qilinmaydi.
- Review kamida bitta izoh bilan yakunlanadi.
- CI yashil bo'lmasa, merge bloklanadi.
- Merge’dan keyin branch o'chiriladi.

## 9. Sprint ritmi

| Tadbir | Vaqt | Natija |
|---|---|---|
| Sprint planning | Sprint 1-kuni, 60 daq | Sprint maqsadi va qamrov |
| Daily stand-up | Har kuni, 10 daq | Bloklar va reja |
| Backlog refinement | Har chorshanba, 30 daq | Story’lar tayyorlanadi |
| Sprint review | Oxirgi kun, 30 daq | Demo va qabul |
| Retrospective | Review’dan keyin, 30 daq | 2–3 ta action item |

## 10. Havolalar

- Repozitoriy: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi
- Milestones: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/milestones
- Issues: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/issues
- Pull requests: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/pulls
- Demo: https://bobur236.github.io/sport-zali-boshqaruv-tizimi/
