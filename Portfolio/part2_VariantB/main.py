"""main.py - kiçik nümunə ilə üç alqoritmin işini, sabitliyi və qiymət aralığı axtarışını göstərir.
İşlətmək üçün:  python main.py"""
from sorting import (Product, insertion_sort, merge_sort, quick_sort,
                     price_range_search)

# idx = əvvəlki reytinq sırası (0 ən yüksək reytinq). Eyni qiymətli məhsullarda bu sıra qorunmalıdır.
products = [
    Product(0, "Noutbuk A", 1200, 4.9),
    Product(1, "Telefon B", 800, 4.8),
    Product(2, "Qulaqlıq C", 150, 4.7),
    Product(3, "Telefon D", 800, 4.6),
    Product(4, "Planşet E", 500, 4.5),
    Product(5, "Qulaqlıq F", 150, 4.4),
    Product(6, "Telefon G", 800, 4.3),
    Product(7, "Siçan H", 50, 4.2),
]


def show(title, items):
    print(title)
    for p in items:
        print(f"  qiymət={p.price:>5}  reytinq-sırası(idx)={p.idx}  {p.name}")
    print()


def stable(items):
    return all(not (a.price == b.price and a.idx > b.idx) for a, b in zip(items, items[1:]))


show("Başlanğıc siyahı (reytinq sırası):", products)
for name, func in [("Insertion Sort", insertion_sort), ("Merge Sort", merge_sort), ("Quick Sort", quick_sort)]:
    result = func(products)
    show(f"{name} -> qiymətə görə artan:", result)
    print(f"  Sabitlik qorunub? {'BƏLİ' if stable(result) else 'XEYR'}  (yalnız 8 element - kiçik nümunədir)\n")

sorted_products = merge_sort(products)
found = price_range_search(sorted_products, 150, 800)
show("Qiymət aralığı [150, 800] axtarışı:", found)

# Böyük nümunə: 1000 məhsul, yalnız 20 fərqli qiymət (çoxlu təkrar) - sabitlik fərqi aydın görünür
import random

rng = random.Random(1)
big = [Product(i, "M" + str(i), rng.randint(1, 20), 4.0) for i in range(1000)]


def violations(items):
    return sum(1 for a, b in zip(items, items[1:]) if a.price == b.price and a.idx > b.idx)


print("Böyük nümunə (N=1000, 20 fərqli qiymət) - sabitlik pozuntularının sayı:")
for name, func in [("Insertion Sort", insertion_sort), ("Merge Sort", merge_sort), ("Quick Sort", quick_sort)]:
    v = violations(func(big))
    print(f"  {name:<15}: {v:>4} pozuntu -> {'SABİT' if v == 0 else 'SABİT DEYİL'}")
