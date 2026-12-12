# mathlnht

**Bách khoa toán học bằng Python – giao diện hàm tiếng Việt.**

`mathlnht` là thư viện toán học cá nhân, bắt đầu bằng các công cụ tương tự thư viện `math` chuẩn của Python và mở rộng thêm số học, dãy số, ngẫu nhiên, xác suất, thống kê và bảng tra cứu.

## Cài đặt

Từ GitHub:

```bash
pip install git+https://github.com/Hoangyhaihsa/mathlnht.git
```

Sau khi phát hành lên PyPI, dự kiến có thể cài bằng `pip install mathlnht`.

## Bắt đầu

```python
import mathlnht as ml

print(ml.can(25))                  # 5.0
print(ml.ucln(24, 36))             # 12
print(ml.bcnn(12, 18))             # 36
print(ml.day_fibonacci(8))         # [0, 1, 1, 2, 3, 5, 8, 13]
print(ml.ngau_nhien(1, 100))       # một số nguyên ngẫu nhiên
print(ml.to_hop(10, 3))            # 120

# Xem danh sách lệnh và cách dùng
ml.help_lnht()
```

## Trợ giúp

Có ba cách xem hướng dẫn:

```python
import mathlnht as ml
ml.help_lnht()             # Xem toàn bộ lệnh
ml.help_lnht("so_hoc")     # Xem một nhóm lệnh
ml.help_lnht("ucln")       # Xem hướng dẫn của một hàm
```

Trong terminal:

```bash
python -m mathlnht help
python -m mathlnht help ucln
mathlnht help
help-lnht
```

Lưu ý: `help lnht` không phải cú pháp Python. Trong Python, dùng `ml.help_lnht()`; trong terminal, dùng `mathlnht help` hoặc `help-lnht`.

## Các nhóm chức năng

- **Cơ bản:** căn, lũy thừa, giai thừa, logarit, lượng giác, làm tròn và hằng số.
- **Số học:** UCLN, BCNN, kiểm tra số nguyên tố và phân tích thừa số nguyên tố.
- **Dãy số:** dãy liên tiếp, cấp số cộng, cấp số nhân, Fibonacci, số nguyên tố và truy hồi.
- **Ngẫu nhiên:** tạo số, chọn phần tử, lấy mẫu và xáo trộn.
- **Xác suất:** tổ hợp, chỉnh hợp, hoán vị, xác suất cổ điển và phân phối nhị thức.
- **Thống kê:** trung bình, kỳ vọng, phương sai và độ lệch chuẩn.
- **Bảng:** bảng nhân, ước số và số nguyên tố.

## Quy ước

- Tên hàm tiếng Việt không dấu, ngắn gọn và dễ gõ.
- Các hàm lượng giác nhận góc theo **radian**, giống Python `math`.
- Các hàm có tiền tố `day_` tạo danh sách theo số lượng hoặc giới hạn được mô tả trong docstring.
- Dự án đang ở giai đoạn khởi đầu; API có thể được mở rộng và hoàn thiện qua các phiên bản.

## Phát triển

```bash
git clone https://github.com/Hoangyhaihsa/mathlnht.git
cd mathlnht
python -m pip install -e ".[dev]"
pytest
```

## Giấy phép

MIT. Xem [LICENSE](LICENSE).
