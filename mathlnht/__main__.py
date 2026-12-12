"""Cho phep chay: python -m mathlnht help."""
import sys
from . import help_lnht


def main():
    args = sys.argv[1:]
    if not args or args[0].lower() in {"help", "--help", "-h"}:
        help_lnht(args[1] if len(args) > 1 else None)
        return 0
    print("Lenh khong hop le. Dung: mathlnht help [ten_nhom_hoac_ham]")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
