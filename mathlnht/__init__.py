"""mathlnht - Thu vien toan hoc voi API tieng Viet."""

from __future__ import annotations

import math as _math
import random as _random
import statistics as _statistics
from collections import Counter as _Counter

__version__ = "0.1.0"

PI = _math.pi
E = _math.e
TAU = _math.tau
VO_CUNG = _math.inf
NAN = _math.nan


def can(x):
    """Can bac hai cua x."""
    return _math.sqrt(x)


def can_n(x, n):
    """Can bac n cua x (n la so nguyen duong)."""
    if not isinstance(n, int) or isinstance(n, bool) or n <= 0:
        raise ValueError("n phai la so nguyen duong")
    if x < 0 and n % 2 == 0:
        raise ValueError("Khong the lay can bac chan cua so am trong tap so thuc")
    return -((-x) ** (1 / n)) if x < 0 else x ** (1 / n)


def mu(x, n):
    """Tinh x mu n."""
    return x ** n


def log(x, co_so=_math.e):
    """Logarit co so co_so cua x."""
    if co_so <= 0 or co_so == 1:
        raise ValueError("Co so logarit phai duong va khac 1")
    if x <= 0:
        raise ValueError("So can logarit phai duong")
    return _math.log(x, co_so)


def sin(x):
    """Sin cua goc x tinh bang radian."""
    return _math.sin(x)


def cos(x):
    """Cos cua goc x tinh bang radian."""
    return _math.cos(x)


def tan(x):
    """Tan cua goc x tinh bang radian."""
    return _math.tan(x)


def gt(n):
    """Giai thua n!."""
    return _math.factorial(n)


def tuyet_doi(x):
    return abs(x)


def tron(x):
    """Lam tron den so nguyen gan nhat (quy tac Python)."""
    return round(x)


def nguyen(x):
    """Lay phan nguyen theo huong ve 0."""
    return _math.trunc(x)


def ucln(a, b):
    """Uoc chung lon nhat cua hai so nguyen."""
    return _math.gcd(a, b)


def bcnn(a, b):
    """Boi chung nho nhat cua hai so nguyen."""
    return _math.lcm(a, b)


def la_nguyen_to(n):
    """Kiem tra n co phai so nguyen to hay khong."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def phan_tich_thua_so(n):
    """Tra ve danh sach cac thua so nguyen to cua n (n >= 2)."""
    if not isinstance(n, int) or isinstance(n, bool) or n < 2:
        raise ValueError("n phai la so nguyen >= 2")
    ket_qua = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            ket_qua.append(d)
            n //= d
        d += 1
    if n > 1:
        ket_qua.append(n)
    return ket_qua


def day(a, b):
    """Day so nguyen tu a den b, co bao gom hai dau neu di dung chieu."""
    buoc = 1 if b >= a else -1
    return list(range(a, b + buoc, buoc))


def buoc(a, b, k):
    """Day tu a den truoc khi vuot b, voi buoc k (bao gom a)."""
    if k == 0:
        raise ValueError("Buoc k khong duoc bang 0")
    if (b - a) * k < 0:
        return []
    return list(range(a, b + (1 if k > 0 else -1), k))


def day_fibonacci(n):
    """Tra ve n so Fibonacci dau tien, bat dau tu 0, 1."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("n phai la so nguyen khong am")
    ds = []
    a, b = 0, 1
    for _ in range(n):
        ds.append(a)
        a, b = b, a + b
    return ds


def day_nguyen_to(n):
    """Tra ve cac so nguyen to khong vuot qua n."""
    if n < 2:
        return []
    sang = [True] * (n + 1)
    sang[0:2] = [False, False]
    for p in range(2, _math.isqrt(n) + 1):
        if sang[p]:
            sang[p*p:n+1:p] = [False] * (((n - p*p) // p) + 1)
    return [i for i, la in enumerate(sang) if la]


def cap_so_cong(a, d, n):
    """Cap so cong gom n phan tu, so dau a va cong sai d."""
    if n < 0:
        raise ValueError("n phai khong am")
    return [a + i*d for i in range(n)]


def cap_so_nhan(a, q, n):
    """Cap so nhan gom n phan tu, so dau a va cong boi q."""
    if n < 0:
        raise ValueError("n phai khong am")
    return [a * q**i for i in range(n)]


def tong(ds):
    return sum(ds)


def tich(ds):
    return _math.prod(ds)


def lon_nhat(ds):
    return max(ds)


def nho_nhat(ds):
    return min(ds)


def dem(ds):
    return len(ds)


def sap_xep(ds, tang=True):
    return sorted(ds, reverse=not tang)


def dao(ds):
    return list(reversed(ds))


def loc_chan(ds):
    return [x for x in ds if x % 2 == 0]


def loc_le(ds):
    return [x for x in ds if x % 2 != 0]


def xoa_trung(ds):
    return list(dict.fromkeys(ds))


def ngau_nhien(a, b):
    """Lay so nguyen ngau nhien trong [a, b]. Khong dung cho bao mat."""
    return _random.randint(a, b)


def thuc(a, b):
    """Lay so thuc ngau nhien trong [a, b]. Khong dung cho bao mat."""
    return _random.uniform(a, b)


def chon(ds):
    return _random.choice(ds)


def lay(ds, n):
    """Lay ngau nhien n phan tu khong lap."""
    return _random.sample(list(ds), n)


def tron_day(ds):
    """Tra ve ban sao da duoc xao tron."""
    ket_qua = list(ds)
    _random.shuffle(ket_qua)
    return ket_qua


def bit():
    return _random.choice([0, 1])


def xac_suat(p):
    """Tra ve True voi xac suat p trong [0, 1]; khong dung cho bao mat."""
    if not 0 <= p <= 1:
        raise ValueError("p phai nam trong [0, 1]")
    return _random.random() < p


def to_hop(n, k):
    return _math.comb(n, k)


def chinh_hop(n, k):
    return _math.perm(n, k)


def hoan_vi(n):
    return _math.factorial(n)


def trung_binh(ds):
    return _statistics.mean(ds)


def trung_vi(ds):
    return _statistics.median(ds)


def phuong_sai(ds, mau=False):
    """Phuong sai; mau=True de tinh phuong sai mau."""
    return _statistics.variance(ds) if mau else _statistics.pvariance(ds)


def do_lech_chuan(ds, mau=False):
    return _statistics.stdev(ds) if mau else _statistics.pstdev(ds)


def ky_vong(ds):
    """Ky vong cua danh sach gia tri dong kha nang."""
    return trung_binh(ds)


def bang_nhan(n):
    return [n * i for i in range(1, 11)]


def bang_uoc(n):
    if n == 0:
        raise ValueError("So 0 co vo so uoc")
    return [i for i in range(1, abs(n) + 1) if n % i == 0]


def bang_tan_so(ds):
    return dict(_Counter(ds))


_HUONG_DAN = {
    "co_ban": {
        "can(x)": "Can bac hai cua x.",
        "can_n(x, n)": "Can bac n cua x.",
        "mu(x, n)": "Tinh x mu n.",
        "log(x, co_so=E)": "Logarit co so co_so.",
        "gt(n)": "Giai thua n!.",
        "tron(x)": "Lam tron den so nguyen gan nhat.",
        "tuyet_doi(x)": "Gia tri tuyet doi.",
        "sin(x), cos(x), tan(x)": "Ham luong giac; goc tinh bang radian.",
        "nguyen(x)": "Lay phan nguyen theo huong ve 0.",
    },
    "so_hoc": {
        "ucln(a, b)": "Uoc chung lon nhat.",
        "bcnn(a, b)": "Boi chung nho nhat.",
        "la_nguyen_to(n)": "Kiem tra so nguyen to.",
        "phan_tich_thua_so(n)": "Phan tich thanh thua so nguyen to.",
    },
    "day_so": {
        "day(a, b)": "Day so nguyen tu a den b, bao gom hai dau.",
        "buoc(a, b, k)": "Day so voi buoc k.",
        "day_fibonacci(n)": "n so Fibonacci dau tien, bat dau 0, 1.",
        "day_nguyen_to(n)": "Cac so nguyen to khong vuot qua n.",
        "cap_so_cong(a, d, n)": "Cap so cong n phan tu.",
        "cap_so_nhan(a, q, n)": "Cap so nhan n phan tu.",
        "tong(ds), tich(ds)": "Tong va tich cac phan tu.",
        "sap_xep(ds, tang=True)": "Sap xep danh sach.",
        "lon_nhat(ds), nho_nhat(ds)": "Gia tri lon nhat va nho nhat.",
        "dem(ds)": "So phan tu cua day.",
        "dao(ds)": "Dao nguoc day.",
        "loc_chan(ds), loc_le(ds)": "Loc so chan va so le.",
        "xoa_trung(ds)": "Xoa phan tu trung, giu thu tu dau tien.",
    },
    "ngau_nhien": {
        "ngau_nhien(a, b)": "So nguyen ngau nhien trong [a, b].",
        "thuc(a, b)": "So thuc ngau nhien.",
        "chon(ds)": "Chon mot phan tu.",
        "lay(ds, n)": "Lay n phan tu khong lap.",
        "tron_day(ds)": "Xao tron ban sao danh sach.",
        "bit()": "Tra ve 0 hoac 1.",
        "xac_suat(p)": "Tra ve True voi xac suat p trong [0, 1].",
    },
    "to_hop_xac_suat": {
        "to_hop(n, k)": "So cach chon k tu n.",
        "chinh_hop(n, k)": "So chinh hop chap k cua n.",
        "hoan_vi(n)": "So hoan vi cua n phan tu.",
        "ky_vong(ds)": "Trung binh cua cac gia tri dong kha nang.",
    },
    "thong_ke": {
        "trung_binh(ds)": "Gia tri trung binh.",
        "trung_vi(ds)": "Trung vi.",
        "phuong_sai(ds, mau=False)": "Phuong sai tong the; mau=True la phuong sai mau.",
        "do_lech_chuan(ds, mau=False)": "Do lech chuan.",
        "bang_tan_so(ds)": "Bang tan so cac gia tri.",
    },
    "bang": {
        "bang_nhan(n)": "Bang nhan tu 1 den 10.",
        "bang_uoc(n)": "Danh sach uoc duong cua n.",
        "bang_tan_so(ds)": "Bang tan so.",
    },
}


def help_lnht(lenh=None):
    """Hien thi danh sach lenh mathlnht hoac huong dan mot nhom/ham."""
    if lenh is None:
        print(f"mathlnht v{__version__} - CAC LENH CO SAN")
        print("Goi y: help_lnht('so_hoc') hoac help_lnht('ucln')")
        for nhom, muc in _HUONG_DAN.items():
            print(f"\n[{nhom}]")
            for ten, mo_ta in muc.items():
                print(f"  {ten:<34} {mo_ta}")
        print("\nCac ham khac: lon_nhat, nho_nhat, dem, dao, loc_chan, loc_le, xoa_trung.")
        print("Trong terminal: mathlnht help | python -m mathlnht help")
        return
    khoa = str(lenh).strip().lower()
    if khoa in _HUONG_DAN:
        print(f"[{khoa}]")
        for ten, mo_ta in _HUONG_DAN[khoa].items():
            print(f"  {ten:<34} {mo_ta}")
        return
    for muc in _HUONG_DAN.values():
        for ten, mo_ta in muc.items():
            if khoa in (ten.split("(")[0], ten):
                print(f"{ten}: {mo_ta}")
                return
    raise ValueError(f"Khong tim thay lenh/nhom: {lenh!r}. Goi help_lnht() de xem tat ca.")


__all__ = [ten for ten in globals() if not ten.startswith("_")]
