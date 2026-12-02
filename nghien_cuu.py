"""Nghiên cứu mở rộng: đo thời gian report_fast trên 50.000 đơn.

So sánh hai cách đo:
  1. 20 lần tự bấm time.perf_counter quanh mỗi lần gọi.
  2. timeit.repeat(repeat=5, number=10): 5 lần, mỗi lần đo 10 lần gọi liên tiếp.

Chạy: python nghien_cuu.py
"""
import statistics
import time
import timeit

from bao_cao_ca import make_big_orders, report_fast

N = 50000
TOP = 3


def measure_perf_counter(orders, times=20):
    """Gọi report_fast times lần, mỗi lần đo riêng bằng perf_counter; trả về list ms."""
    samples = []
    for _ in range(times):
        start = time.perf_counter()
        report_fast(orders, TOP)
        samples.append((time.perf_counter() - start) * 1000)
    return samples


def main():
    orders = make_big_orders(N)

    # Lần chạy mồi: nạp hàm và dữ liệu vào bộ nhớ đệm, không tính vào kết quả.
    report_fast(orders, TOP)

    samples = measure_perf_counter(orders)
    print(f"20 lần perf_counter riêng lẻ trên {N:,} đơn (ms):")
    print("  từng lần:", ", ".join(f"{t:.2f}" for t in samples))
    print(f"  nhỏ nhất: {min(samples):.2f}")
    print(f"  lớn nhất: {max(samples):.2f}")
    print(f"  trung vị: {statistics.median(samples):.2f}")

    # timeit trả về tổng thời gian của number lần gọi, nên chia number để ra 1 lần.
    repeats = timeit.repeat(lambda: report_fast(orders, TOP), repeat=5, number=10)
    per_run = [total / 10 * 1000 for total in repeats]
    print()
    print("timeit.repeat(repeat=5, number=10) (ms cho 1 lần gọi):")
    print("  từng lần:", ", ".join(f"{t:.2f}" for t in per_run))
    print(f"  nhỏ nhất: {min(per_run):.2f}")
    print(f"  lớn nhất: {max(per_run):.2f}")
    print(f"  trung vị: {statistics.median(per_run):.2f}")

    print()
    print("Vì sao các lần đo chênh nhau: CPU còn chạy tiến trình khác, bộ nhớ đệm và")
    print("tần số CPU thay đổi, garbage collector có thể chạy xen vào, lần đầu còn")
    print("phải nạp code/dữ liệu. Vì vậy nên lặp nhiều lần và dùng giá trị nhỏ nhất")
    print("hoặc trung vị thay vì tin vào một lần đo duy nhất.")


if __name__ == "__main__":
    main()
