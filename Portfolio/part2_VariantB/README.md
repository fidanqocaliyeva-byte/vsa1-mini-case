# Variant B: E-Ticarət Məhsul Axtarışı və Çeşidləmə Mühərriki

**Kurs:** Verilənlər strukturları və alqoritmlər  
**Müəllif:** <Ad Soyad, qrup>  
**Dil:** Python 3

## Qovluq strukturu
| Fayl | Təyinatı |
|---|---|
| `sorting.py` | Product sinfi, Insertion/Merge/Quick Sort (əl ilə), qiymət aralığı axtarışı |
| `main.py` | Kiçik nümunə ilə alqoritmlərin, sabitliyin və axtarışın nümayişi |
| `tests.py` | 15 unit/edge-case testi |
| `benchmark.py` | Taymer ilə ölçmə -> `results.csv`, `search_results.csv` |
| `plot_results.py` | `results.csv`-dən `results.png` qrafiki |
| `results.png` | Performans qrafiki |

## İşlətmək
```
python main.py            # nümayiş
python tests.py           # testlər
python benchmark.py       # ölçmə (~35 san)
python plot_results.py    # qrafik (pip install matplotlib)
```

---
## 1. Problem Analizi və Struktur Seçimi (2.0 bal)

**Problem.** N məhsul (ad, qiymət, reytinq) qiymətə görə çeşidlənməlidir; eyni qiymətli məhsulların əvvəlki reytinq sırası pozulmamalıdır (sabitlik). Sonra qiymət aralığında axtarış aparılmalıdır.

| Alqoritm | Zaman (orta) | Zaman (ən pis) | Əlavə yaddaş | Sabit? |
|---|---|---|---|---|
| Insertion Sort | O(n²) | O(n²) | O(1) | Bəli |
| Merge Sort | O(n log n) | O(n log n) | O(n) | Bəli |
| Quick Sort | O(n log n) | O(n²) | O(log n) | Xeyr |

**Seçim və əsaslandırma (öz sözlərinizlə tamamlayın):**
- Sabitlik tələbi olduğu üçün Quick Sort birbaşa uyğun deyil, çünki bölmə zamanı bərabər elementlər yer dəyişir.
- Merge Sort: sabitlik + zəmanətli O(n log n) verir, əvəzində O(n) əlavə yaddaş tələb edir (time-space trade-off).
- Insertion Sort: yaddaşa qənaət edir və demək olar ki, sıralı girişdə O(n) işləyir, lakin böyük N üçün yararsızdır.
- Quick Sort: ən az əlavə yaddaş və praktikada sürətlidir, amma sabit deyil. Sabitlik lazım olsa, açara `idx` əlavə edərək (qiymət, idx) cütü ilə çeşidləmək olar.
- Axtarış: qiymətə görə çeşidlənmiş siyahıda ikili axtarış O(log n + k); çeşidləmə bir dəfə edilir, sonra hər sorğu ucuzdur. Çeşidlənməmiş siyahıda xətti axtarış hər sorğuda O(n).

**Quick Sort-un mühəndis qərarları:** təsadüfi pivot (artan/azalan girişdə O(n²)-nin qarşısı), 3-yollu bölmə (çoxlu təkrar qiymət), kiçik tərəfə rekursiya (dərinlik O(log n)).

## 2. Mənbə Kodu və Sənədləşdirmə (2.5 bal)
Kod `sorting.py` faylındadır; hazır `sort/sorted/heapq` istifadə olunmayıb, hər funksiya şərhlərlə izah olunub.
> Qeyd: `sorted()` yalnız `tests.py`-də gözlənilən nəticəni yoxlamaq və `benchmark.py`-də test datası hazırlamaq üçün işlənib, alqoritmlərin özündə yox.

## 3. Test Halları (1.5 bal)
`tests.py` 15 test ehtiva edir: boş siyahı, tək element, təkrarlanan açarlar, sabitlik, mənfi/sıfır dəyərlər, artıq sıralanmış, tərs sıralanmış, təsadüfi (sorted ilə müqayisə), girişin dəyişməməsi, bütün açarlar eyni, və 5 axtarış testi (sərhədlər, uyğun gəlməyən aralıq, yanlış aralıq, boş siyahı, xətti axtarışla müqayisə).
Nəticə: `Ran 15 tests ... OK` (ekran görüntüsü əlavə edin).

## 4. Nəzəri və Empirik Performans Analizi (2.0 bal)

### Nəzəri mürəkkəblik
| Əməliyyat | O (ən pis) | Ω (ən yaxşı) | Θ (orta) |
|---|---|---|---|
| Insertion Sort | O(n²) | Ω(n) | Θ(n²) |
| Merge Sort | O(n log n) | Ω(n log n) | Θ(n log n) |
| Quick Sort (təsadüfi pivot) | O(n²) | Ω(n log n) | Θ(n log n) |
| İkili axtarış (lower/upper bound) | O(log n) | Ω(1) | Θ(log n) |
| Aralıq axtarışı (k nəticə) | O(log n + k) | Ω(log n) | Θ(log n + k) |
| Xətti aralıq axtarışı | O(n) | Ω(n) | Θ(n) |

### Empirik nəticələr
`python benchmark.py` və `python plot_results.py` işlədin və **öz kompüterinizdə** alınan cədvəli bura yapışdırın (`results.csv`), qrafiki (`results.png`) əlavə edin. Mənim işlətdiyim nümunə (sizinkindən fərqli ola bilər):

| N | Giriş | Insertion (ms) | Merge (ms) | Quick (ms) |
|---|---|---|---|---|
| 10 000 | təsadüfi | ~2617 | ~29 | ~15 |
| 10 000 | artan | ~1 | ~16 | ~14 |
| 10 000 | azalan | ~5275 | ~19 | ~14 |
| 100 000 | təsadüfi | - | ~446 | ~293 |

### Şərh (nəticələrinizə baxıb yazın)
- Insertion: təsadüfi və azalan girişdə N 2 dəfə artanda vaxt ~4 dəfə artır (O(n²)); artan girişdə demək olar ki, xətti.
- Merge və Quick: N artdıqca n log n qanunu ilə böyüyür; Quick adətən Merge-dən sürətlidir.
- Sabitlik: Insertion və Merge-də pozuntu 0, Quick Sort-da yüzlərlə/minlərlə pozuntu (benchmark çıxışının "Pozuntu" sütunu).
- Axtarış: 1000 sorğu üçün ikili axtarış xətti axtarışdan dəfələrlə sürətlidir və N artdıqca fərq böyüyür.

## 5. Texniki Refleksiya və AI Şəffaflıq Bəyanatı (2.0 bal)

### Texniki refleksiya (1.0 bal) - ÖZ təcrübənizlə yazın
Nümunə qaralama (dəyişdirin, yalnız doğrudan qarşılaşdığınızı saxlayın):
- *Əsas problem:* Quick Sort-un sabit olmaması və ya sıralı girişdə pivot seçimi (sonuncu element pivot olarsa rekursiya dərinliyi aşır / O(n²)). Həll: təsadüfi pivot, 3-yollu bölmə, kiçik tərəfə rekursiya.
- *Məhdudiyyət:* Python-da Insertion Sort N = 10⁴-dən yuxarı çox yavaşdır; Merge Sort O(n) əlavə yaddaş işlədir.
- *N > 10⁷ üçün optimallaşdırma:* Merge Sort-u yerində/blok-blok (external merge sort) işlətmək, kiçik alt massivlərdə Insertion Sort-a keçmək (hibrid, Timsort kimi), çeşidləməni paralel icra etmək (multiprocessing), daha sürətli dil/kitabxana (C++/NumPy), məlumatı diskdən hissə-hissə oxumaq, aralıq axtarışı üçün qiymətə görə indeks (B-ağacı) saxlamaq və hər dəfə yenidən çeşidləməmək.

### AI Bəyanatı (1.0 bal) - DÜZGÜN doldurun
AI istifadə etmisinizsə, mərhələni və promptu açıq yazın. Şablon:
> Bu işdə süni intellekt (Claude) istifadə etmişəm. Mərhələ: <ideya / kod yazımı / test / debugging>. Sorğu (prompt): "<promptunuzun mətni>". AI-nin yazdığı kodu oxuyub başa düşdüm, ... funksiyalarını şifahi izah edə bilərəm.

İstifadə etməmisinizsə: *"Bu işdə süni intellekt vasitələrindən istifadə etməmişəm."*
