# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output và luồng chương trình

### 1.1. Bảng Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Ghi đơn mới (`add_menu`) | Số thứ tự món 1–5 (chuỗi), số ly 1–20 (chuỗi) | `Đã ghi TCH0007: 2 ly Trà đào cam sả.` | Món ngoài 1–5 hoặc không phải số: `Lỗi: Món phải là số từ 1 đến 5`; số ly ngoài 1–20 hoặc không phải số nguyên: `Lỗi: Số ly phải là số nguyên từ 1 đến 20` |
| 2. Báo cáo cuối ca (`report_menu`) | Không nhập; dùng sổ hiện tại, `top = 3` | `Tổng: 11 ly, 4 món.` / `Bán chạy nhất: Trà đào cam sả (4 ly).` / `3 đơn gần nhất: TCH0006, TCH0005, TCH0004` | Sổ rỗng: `Ca này chưa có đơn nào.` |
| 3. Tra cứu đơn (`find_menu`) | Mã đơn (chuỗi, không phân biệt hoa thường, bỏ khoảng trắng hai đầu) | `TCH0003: 3 ly Cà phê sữa đá.` | Không có mã: `Không tìm thấy đơn.` |
| 4. Đo so sánh (`benchmark_menu`) | Không nhập; dùng `SIZES = (5000, 10000, 20000)` | Bảng `n \| bản cũ (ms) \| bản mới (ms)`, từ dòng thứ hai kèm hệ số `(x…)` so với dòng trước | Không có bẫy dữ liệu; không đo bản cũ với 200.000 đơn vì quá chậm |
| 5. Thoát | `5` | `Đã chốt ca. Hẹn gặp lại!` rồi kết thúc chương trình | — |
| Menu chính | Số 1–5 (chuỗi) | Mở chức năng tương ứng | Lựa chọn khác: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu, **không thoát** |

Các bẫy riêng của `report_fast` (kiểm tra bằng `kiem_tra.py`):

| Bẫy | Kết quả đúng |
|---|---|
| `top = 0` | Phần tử thứ 5 của bộ kết quả là `[]` |
| `top` lớn hơn số đơn | Trả **toàn bộ** mã đơn, mới nhất trước |
| Sổ rỗng | `(0, 0, None, 0, [])` |
| Hai món bằng số ly | Lấy món **xuất hiện trước** trong sổ (dùng so sánh `>` thay vì `>=`) |
| Gọi `report_fast` | Không được làm đổi `orders`; không dùng `report_slow`, `insert(0, …)`, `pop(0)`, nối `+` trong vòng lặp, `dict`, `set` |

### 1.2. Luồng chương trình

```
main():
    orders = make_orders()                  # 6 đơn mẫu
    lặp mãi:
        show_menu()
        menu = input("Chọn chức năng (1-5): ")
        nếu menu == "1": add_menu(orders)
        nếu menu == "2": report_menu(orders)
        nếu menu == "3": find_menu(orders)
        nếu menu == "4": benchmark_menu()
        nếu menu == "5": in "Đã chốt ca. Hẹn gặp lại!"; thoát
        ngược lại: in "Lựa chọn không hợp lệ, ..."; tiếp tục lặp
```

- `add_menu`: in 5 món theo `DRINKS` → hỏi món → hỏi số ly → gọi `add_order`. `add_order` kiểm tra **món trước, số ly sau**; chỉ khi cả hai hợp lệ mới tạo `[mã, tên món, số ly]` và `append` vào sổ. `ValueError` được bắt tại menu và in `Lỗi: <câu lỗi>`.
- `report_menu`: nếu sổ rỗng in thông báo; ngược lại gọi `report_fast(orders, 3)` rồi in 3 dòng báo cáo (dùng `join` cho danh sách mã).
- `find_menu`: gọi `find_order`; `None` thì in không tìm thấy, có thì in `mã: số ly tên món.`
- `benchmark_menu`: gọi `benchmark(SIZES)`; in tiêu đề, từng dòng `n | ms cũ | ms mới`; hệ số `(x…)` = thời gian dòng hiện tại / thời gian dòng ngay trước (tính trên số thô, chỉ làm tròn lúc in).
- Sổ `orders` được truyền **tham chiếu** vào các hàm, nên đơn mới `append` trong `add_order` hiện ra ngay ở báo cáo và tra cứu.

## 2. Các đoạn của `report_slow`

Gọi `n` = số đơn, `d` = số món khác nhau trong sổ.

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Big-O |
|---|---|---|---|---|
| 1. Dựng `drinks` | Gom tên món khác nhau, giữ thứ tự xuất hiện | `order[1] not in drinks` (quét list) và `drinks = drinks + [order[1]]` (tạo list mới, copy toàn bộ) | `n·d` lần so sánh; tối đa `d` lần copy, mỗi lần ≤ `d` phần tử | `O(n·d)`, xấu nhất `O(n²)` khi `d ≈ n` |
| 2. Tìm món bán chạy | Với từng món, quét lại toàn sổ để cộng ly | Không sửa list, chỉ đọc | `d·n` lần so sánh và cộng | `O(n·d)` |
| 3. Tính tổng ly | Cộng `order[2]` của mọi đơn | Duyệt list | `n` phép cộng | `O(n)` |
| 4. Lấy `top` đơn gần nhất | Chèn mã mới vào **đầu** `recent`, rồi cắt đuôi | `recent.insert(0, …)` dịch toàn bộ phần tử đang có; `recent.pop()` lấy từ cuối | `0 + 1 + … + (n−1) = n(n−1)/2` lần dịch; tối đa `n` lần `pop` (mỗi lần `O(1)`) | **`O(n²)`** |

Tổng: `O(n² + n·d)` thời gian, `O(n + d)` bộ nhớ phụ.

**Đoạn chậm nhất khi n lớn là đoạn 4 (`insert(0, …)`)**. Với `n = 20.000`, đoạn này cần khoảng `20.000 × 19.999 / 2 ≈ 2·10⁸` lần dịch phần tử, trong khi đoạn 2 với `d = 30` chỉ khoảng `6·10⁵` phép so sánh. Vì vậy khi `n` tăng gấp đôi, thời gian bản cũ tăng gần gấp 4 (số đo thực tế tăng `x3.3`), đúng dấu hiệu của `O(n²)`.

## 3. Thiết kế `report_fast`

| Đoạn của bản cũ | Thay bằng | Big-O mới |
|---|---|---|
| Dựng `drinks` bằng `in` + nối `+` | Một lượt quét: `total += order[2]`; tìm tên món trong `drinks`, nếu chưa có thì `append` vào `drinks` và `cups`, nếu có thì cộng dồn `cups[index] += order[2]` | `O(n·d)` (d nhỏ, thực tế gần `O(n)`) |
| Quét lại toàn sổ cho từng món | Đã cộng dồn `cups` song song với `drinks` ngay trong lượt quét trên; chỉ cần một vòng `d` phần tử để chọn max | `O(d)` |
| Tính tổng bằng vòng riêng | Cộng luôn `total` trong lượt quét trên | `O(n)` (gộp vào trên) |
| `recent.insert(0, …)` | Tính `start = max(0, len(orders) - top)` rồi duyệt **ngược** từ cuối sổ, `append` đúng `top` mã | `O(min(top, n))` |
| Cắt đuôi bằng `pop()` | Không cần, vì đã duyệt đúng số phần tử | — |

- Kết quả giữ đúng bản cũ: món bán chạy chọn bằng `cups[i] > best_cups` nên khi bằng ly sẽ giữ món xuất hiện trước; `top = 0` cho `[]`; `top > n` cho toàn bộ sổ đảo ngược; sổ rỗng cho `(0, 0, None, 0, [])`.
- Không dùng `dict`, `set`, `insert(0)`, `pop(0)`, không nối `+` trong vòng lặp, không sửa `orders` (chỉ đọc).

| Bản | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| `report_slow` | `O(n² + n·d)` | `O(n + d)` (list `drinks`, `recent`) |
| `report_fast` | `O(n·d + top)`, thực tế `O(n + top)` vì `d` nhỏ | `O(d + top)` |

### Số đo chức năng 4 trên máy

Môi trường: Windows, Python 3.15.2, đo bằng `timeit` (một lần chạy mỗi hàm cho mỗi `n`, `top = 3`).

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 5.000 | 6.2 | 1.5 |
| 10.000 | 15.1 (x2.4) | 2.9 (x2.0) |
| 20.000 | 49.3 (x3.3) | 6.9 (x2.4) |

- Bản mới tăng gần gấp đôi khi `n` gấp đôi → đúng với `O(n)`.
- Bản cũ tăng nhanh dần (`x2.4` rồi `x3.3`) → đúng với thành phần `O(n²)` của `insert(0)`.
- Kiểm tra thêm: `report_fast` trên 200.000 đơn chạy khoảng **62 ms**, đạt yêu cầu dưới 2 giây.

## Nghiên cứu mở rộng

`time.perf_counter` là đồng hồ có độ phân giải cao nhất, đơn điệu (không bị chỉnh ngược khi hệ thống đổi giờ), phù hợp để đo một khoảng thời gian ngắn. `timeit.repeat(repeat, number)` chạy đo nhiều lần, mỗi lần lặp `number` lần gọi để giảm sai số của đồng hồ; mặc định `timeit` tạm tắt garbage collector trong lúc đo và dùng chính `perf_counter` làm đồng hồ.

Số đo `report_fast` trên 50.000 đơn (`python nghien_cuu.py`, cùng máy):

| Cách đo | Nhỏ nhất | Lớn nhất | Trung vị |
|---|---|---|---|
| 20 lần `perf_counter` riêng lẻ | 14.78 ms | 18.03 ms | 15.66 ms |
| `timeit.repeat(repeat=5, number=10)` | 15.65 ms | 16.17 ms | 15.96 ms |

**Vì sao các lần đo chênh nhau:**

- Hệ điều hành còn chạy tiến trình khác, có thể ngắt chương trình giữa lúc đo; mức ngắt thay đổi theo từng lần.
- Bộ nhớ đệm CPU (cache) lúc nóng/lúc nguội khác nhau; lần đầu còn phải nạp code và dữ liệu.
- Tần số CPU thay đổi (turbo boost, tiết kiệm điện), nhiệt độ máy thay đổi.
- Garbage collector có thể chạy xen vào giữa lúc đo, nhất là khi cấp phát nhiều list.
- `perf_counter` đo từng lần gọi ngắn (~15 ms) nên mỗi mẫu chịu ảnh hưởng của một lần ngắt; `timeit` gộp 10 lần gọi mỗi mẫu, tắt GC nên khoảng dao động hẹp hơn (15.65–16.17 so với 14.78–18.03).

**Vì sao lấy nhỏ nhất hoặc trung vị thay vì một lần đo:**

- Một lần đo có thể rơi đúng lúc bị ngắt hoặc GC → cao bất thường, không đại diện cho thuật toán.
- **Nhỏ nhất** là mẫu ít bị nhiễu nhất, gần với "khả năng tốt nhất" của code trên máy; rất hợp khi so sánh hai thuật toán.
- **Trung vị** là giá trị giữa, không bị các mẫu quá lớn kéo lệch như số trung bình, nên đại diện cho mức thời gian thường gặp.
- Số trung bình cộng dễ bị một vài outlier làm sai lệch, vì vậy ít dùng khi đo hiệu năng.

Nguồn đã đọc và tự kiểm chứng bằng `nghien_cuu.py`:

1. Python Software Foundation, *time — Time access and conversions → `time.perf_counter()`*: <https://docs.python.org/3/library/time.html#time.perf_counter>
2. Python Software Foundation, *timeit — Measure execution time of small code snippets*: <https://docs.python.org/3/library/timeit.html>
3. Python Software Foundation, *`timeit.Timer.repeat()`*: <https://docs.python.org/3/library/timeit.html#timeit.Timer.repeat>
4. Python Software Foundation, *statistics — Mathematical statistics functions → `statistics.median()`*: <https://docs.python.org/3/library/statistics.html#statistics.median>
