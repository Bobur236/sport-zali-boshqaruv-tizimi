# FitZone — MLOps rejasi

Bu hujjat L7 laboratoriya ishi doirasida FitZone tizimining keyingi versiyasida sun'iy intellekt modellarini joriy etish va ularni barqaror boshqarish uchun tuzilgan. 1.0 versiyada ML moduli mavjud emas; quyida uning arxitekturasi, ma'lumot oqimi, monitoringi va joriy etish yo'l xaritasi keltirilgan.

## 1. Maqsad

Sport zalida qarorlarni ma'lumot asosida qabul qilish uchun uchta amaliy modelni joriy etish:

| Model | Vazifa | Kutilayotgan foyda |
|---|---|---|
| **Churn predictor** | Mijozning keyingi 30 kunda zalni tashlab ketish ehtimolini baholash | Ushlab qolish aksiyalarini o'z vaqtida o'tkazish |
| **Tarif tavsiyasi** | Mijozning tashriflari va to'lovlariga mos tarifni tavsiya qilish | O'rtacha chekni oshirish |
| **Guruh bandligi prognozi** | Har bir mashg'ulotga keladigan kishi sonini prognoz qilish | Trener va zal resurslarini rejalashtirish |

## 2. Ma'lumotlar manbalari

```text
Mijozlar (profil, maqsad, trener)
        │
Abonementlar (tarif, boshlanish, tugash, muzlatish)
        │
Tashriflar / davomat (sana, mashg'ulot, qatnashuv)
        │
To'lovlar (summa, usul, sana, tur)
        ▼
  Xom ma'lumotlar qatlami
```

| Manba | Maydonlar | Yangilanish |
|---|---|---|
| `clients` | yosh, jins, maqsad, qo'shilgan sana, trener | har CRUD’da |
| `subscriptions` | tarif, davomiylik, narx, holat | har sotuvda |
| `sessions` | guruh, trener, sig'im, qatnashuvchilar | har davomatda |
| `payments` | summa, usul, sana, tur | har to'lovda |
| Tashqi | bayramlar, ob-havo, mavsum | kunlik (ixtiyoriy) |

**Maxfiylik:** modelga faqat anonimlashtirilgan `client_id` uzatiladi; ism, telefon va e-mail hech qachon feature sifatida ishlatilmaydi. Mijozdan ma'lumotlarni tahlil qilish uchun rozilik olinadi.

## 3. MLOps arxitekturasi

![MLOps quvuri](mlops.png)

### 3.1. Qatlamlar

1. **Ma'lumot yig'ish** — `localStorage`dan kunlik eksport yoki kelajakda PostgreSQL bazasidan CDC.
2. **Xom zona** — S3/MinIO yoki `data/raw/YYYY-MM-DD/*.parquet`.
3. **Transformatsiya** — Python, pandas, `dbt` yoki `Prefect` bilan tozalash va feature engineering.
4. **Feature store** — mijoz darajasidagi agregatlar: oxirgi tashrifdan kunlar, oylik tashriflar soni, to'lovlar muntazamligi, tarif turi.
5. **Trening** — scikit-learn (LogisticRegression, RandomForest, GradientBoosting), vaqt bo'yicha train/validation/test bo'linishi.
6. **Model registry** — MLflow: har bir versiya, giperparametr va metrika saqlanadi.
7. **Deploy** — FastAPI + Docker; `POST /predict/churn`, `POST /recommend/plan`.
8. **Monitoring** — Evidently AI (drift), Prometheus + Grafana (kechikish, xatolik), alertlar Telegram’ga.
9. **Qayta o'qitish** — oyda bir marta yoki drift PSI > 0,25 bo'lganda avtomatik pipeline.

### 3.2. CI/CD/CT

| Bosqich | Vosita | Trigger |
|---|---|---|
| CI | GitHub Actions | Har push va PR |
| Test | pytest, great-expectations | Ma'lumot sifati va model testi |
| CD | Docker + FastAPI | `main`ga merge |
| CT (continuous training) | Prefect/Airflow | Jadval yoki drift signali |

## 4. Feature engineering

| Feature | Formula | Manba |
|---|---|---|
| `days_since_last_visit` | bugun − oxirgi tashrif | sessions |
| `visits_last_30d` | oxirgi 30 kundagi tashriflar soni | sessions |
| `payment_streak` | ketma-ket to'lov oylari | payments |
| `plan_months` | tarif davomiyligi | subscriptions |
| `avg_check` | jami to'lov / to'lovlar soni | payments |
| `group_load` | qatnashuvchilar / sig'im | sessions |
| `season` | oy, bayram bayrog'i | kalendar |

## 5. Model metrikalari

| Model | Asosiy metrika | Maqsad | Qo'shimcha |
|---|---|---:|---|
| Churn | ROC-AUC | ≥ 0,78 | Precision ≥ 0,65, Recall ≥ 0,70 |
| Tarif tavsiyasi | Top-1 accuracy | ≥ 0,60 | NDCG@3 ≥ 0,75 |
| Bandlik prognozi | MAE | ≤ 2,5 kishi | RMSE ≤ 3,5 |

Biznes metrikalari: 30 kunlik qaytish darajasi, o'rtacha chek, guruhlarning o'rtacha to'ldirilishi.

## 6. Monitoring va drift

| Signal | Chegara | Amal |
|---|---|---|
| Data drift (PSI) | > 0,25 | Ogohlantirish, feature’larni tekshirish |
| Model drift (ROC-AUC pasayishi) | > 10% | Qayta o'qitish |
| API xatolik darajasi | > 2% | Rollback |
| Kechikish (p95) | > 300 ms | Optimallashtirish |
| To'lov ma'lumotlarining bo'shligi | > 5% | Pipeline’ni to'xtatish |

Har hafta model kartasi (model card) yangilanadi: versiya, o'qitilgan sana, ma'lumot davri, metrikalar, cheklovlar.

## 7. 90 kunlik yo'l xaritasi

| Hafta | Ish | Natija |
|---|---|---|
| 1–2 | Ma'lumotlar auditi, rozilik va anonimlashtirish siyosati | Data card |
| 3–4 | ETL va feature store MVP | `features.parquet` |
| 5–6 | Churn modeli prototipi | ROC-AUC ≥ 0,75 |
| 7–8 | MLflow registry va API | Docker image |
| 9–10 | Monitoring va alertlar | Grafana dashboard |
| 11–12 | Tarif tavsiyasi modeli | Top-1 ≥ 0,55 |
| 13 | Xavfsizlik va yuklama testi | Hisobot |
| 14 | Pilot: 50 mijozda A/B test | Qaror |

## 8. Xavflar va cheklovlar

| Risk | Chora |
|---|---|
| Ma'lumot kamligi (20 mijoz) | Sintetik emas, real tarix to'planishini kutish; 6 oylik minimum |
| Noto'g'ri tavsiya mijozni yo'qotishi | Tavsiya faqat administratorga ko'rinadi, avtomatik xabar yuborilmaydi |
| Shaxsiy ma'lumotlar | Anonimlashtirish, rolga asoslangan kirish, audit log |
| Model eskirishi | Oylik qayta o'qitish va drift monitoringi |
| Izohlanuvchanlik | SHAP qiymatlari va “nima uchun” paneli |

## 9. Xulosa

MLOps yondashuvi FitZone’ni oddiy CRUD tizimidan prognoz qiluvchi tizimga aylantiradi. Birinchi qadam — ishonchli ma'lumot yig'ish va churn modeli; keyin tarif tavsiyasi va bandlik prognozi qo'shiladi. Har bir model versiyasi, metrikasi va cheklovi model kartasida qayd etiladi.

## 10. Havolalar

- Repozitoriy: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi
- MLOps rejasi: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/blob/main/docs/MLOPS_REJA.md
- MLOps sxemasi: https://github.com/Bobur236/sport-zali-boshqaruv-tizimi/blob/main/docs/mlops.png
- Demo: https://bobur236.github.io/sport-zali-boshqaruv-tizimi/
