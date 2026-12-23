"""sorting.py - Product sinfi, 3 çeşidləmə alqoritmi və qiymət aralığı axtarışı.
Heç bir hazır sort/sorted/heapq istifadə olunmur."""
import random

# ==================== product ====================
class Product:
    """Bir məhsulu təmsil edir.

    idx    -- məhsulun giriş siyahısındakı ilkin mövqeyi (əvvəlki reytinq sırası).
              Sabitliyi (stability) yoxlamaq üçün istifadə olunur.
    name   -- məhsulun adı
    price  -- qiymət (çeşidləmə açarı)
    rating -- reytinq (1.0 - 5.0)
    """

    __slots__ = ("idx", "name", "price", "rating")

    def __init__(self, idx, name, price, rating):
        self.idx = idx
        self.name = name
        self.price = price
        self.rating = rating

    def __repr__(self):
        return f"Product(idx={self.idx}, name={self.name!r}, price={self.price}, rating={self.rating})"


def price_key(p):
    """Standart çeşidləmə açarı: qiymət."""
    return p.price


# ==================== sorts ====================
# ---------------------------------------------------------------- Insertion Sort
def insertion_sort(items, key=price_key):
    a = list(items)
    for i in range(1, len(a)):
        cur = a[i]
        k = key(cur)
        j = i - 1
        # YALNIZ ciddi şəkildə böyük olanları sürüşdürürük (>), bərabərlərə toxunmuruq
        # -> bərabər açarların nisbi sırası qorunur (sabitlik).
        while j >= 0 and key(a[j]) > k:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = cur
    return a


# ---------------------------------------------------------------- Merge Sort
def merge_sort(items, key=price_key):
    return _merge_sort(list(items), key)


def _merge_sort(a, key):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = _merge_sort(a[:mid], key)
    right = _merge_sort(a[mid:], key)
    return _merge(left, right, key)


def _merge(left, right, key):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        # Sağ element YALNIZ ciddi şəkildə kiçik olduqda əvvəl götürülür.
        # Bərabərlikdə sol (əvvəlki) element əvvəl gəlir -> sabitlik.
        if key(right[j]) < key(left[i]):
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ---------------------------------------------------------------- Quick Sort
def quick_sort(items, key=price_key, seed=None):
    """Təsadüfi pivot + 3-yollu bölmə (Dutch National Flag).

    - Təsadüfi pivot: artan/azalan girişdə O(n^2) vəziyyətinin qarşısını alır.
    - 3-yollu bölmə: çoxlu təkrarlanan qiymət olduqda da sürətli qalır.
    - Kiçik hissəyə rekursiya, böyük hissəyə dövr: rekursiya dərinliyi O(log n).
    - Bölmə zamanı elementlər yer dəyişir -> alqoritm SABİT DEYİL.
    """
    a = list(items)
    _quick(a, 0, len(a) - 1, key, random.Random(seed))
    return a


def _quick(a, lo, hi, key, rng):
    while lo < hi:
        pivot = key(a[rng.randint(lo, hi)])
        lt, i, gt = lo, lo, hi
        while i <= gt:
            k = key(a[i])
            if k < pivot:
                a[lt], a[i] = a[i], a[lt]
                lt += 1
                i += 1
            elif k > pivot:
                a[i], a[gt] = a[gt], a[i]
                gt -= 1
            else:
                i += 1
        # a[lo..lt-1] < pivot, a[lt..gt] == pivot, a[gt+1..hi] > pivot
        if (lt - lo) < (hi - gt):
            _quick(a, lo, lt - 1, key, rng)
            lo = gt + 1
        else:
            _quick(a, gt + 1, hi, key, rng)
            hi = lt - 1


# ==================== search ====================
def lower_bound(a, value, key=price_key):
    """key(a[i]) >= value olan ilk indeks (yoxdursa len(a))."""
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if key(a[mid]) < value:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(a, value, key=price_key):
    """key(a[i]) > value olan ilk indeks (yoxdursa len(a))."""
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if key(a[mid]) <= value:
            lo = mid + 1
        else:
            hi = mid
    return lo


def price_range_search(sorted_products, min_price, max_price, key=price_key):
    """[min_price, max_price] aralığındakı məhsullar. Giriş qiymətə görə çeşidlənmiş olmalıdır."""
    if min_price > max_price:
        return []
    left = lower_bound(sorted_products, min_price, key)
    right = upper_bound(sorted_products, max_price, key)
    return sorted_products[left:right]


def linear_range_search(products, min_price, max_price, key=price_key):
    """Müqayisə üçün: çeşidlənməmiş siyahıda xətti axtarış, O(n)."""
    return [p for p in products if min_price <= key(p) <= max_price]
