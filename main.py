"""Chương trình menu dòng lệnh sổ đơn The Coffee House. Chạy: python main.py"""
from bao_cao_ca import DRINKS, make_orders, report_fast, add_order, find_order, benchmark

SIZES = (5000, 10000, 20000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THE COFFEE HOUSE HỒ CON RÙA - SỔ ĐƠN =====")
    print("1. Ghi đơn mới")
    print("2. Báo cáo cuối ca")
    print("3. Tra cứu đơn")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def add_menu(orders):
    """Chức năng 1: in thực đơn đánh số, hỏi số thứ tự món và số ly; in đơn mới hoặc "Lỗi: <thông báo>"."""
    for i in range(len(DRINKS)):
        print(f"{i + 1}. {DRINKS[i]}")

    drink_text = input("Chọn món: ")
    cups_text = input("Số ly: ")
    try:
        order = add_order(orders, drink_text, cups_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi {order[0]}: {order[2]} ly {order[1]}.")


def report_menu(orders):
    """Chức năng 2: báo cáo bằng report_fast với top = 3."""
    if not orders:
        print("Ca này chưa có đơn nào.")
        return

    total, count, best, best_cups, recent = report_fast(orders, 3)
    print(f"Tổng: {total} ly, {count} món.")
    print(f"Bán chạy nhất: {best} ({best_cups} ly).")
    print(f"3 đơn gần nhất: {', '.join(recent)}")


def find_menu(orders):
    """Chức năng 3: tra cứu đơn theo mã."""
    code = input("Mã đơn cần tra cứu: ")
    order = find_order(orders, code)
    if order is None:
        print("Không tìm thấy đơn.")
    else:
        print(f"{order[0]}: {order[2]} ly {order[1]}.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian bản cũ và bản mới với n = 5.000, 10.000, 20.000."""
    rows = benchmark(SIZES)
    print("n | bản cũ (ms) | bản mới (ms)")

    previous = None                     # (n, ms cũ, ms mới) của dòng ngay trước
    for n, ms_slow, ms_fast in rows:
        slow_text = f"{ms_slow:.1f}"
        fast_text = f"{ms_fast:.1f}"
        if previous is not None:        # từ dòng thứ hai mới có hệ số so với dòng trước
            if previous[1] > 0:
                slow_text += f" (x{ms_slow / previous[1]:.1f})"
            if previous[2] > 0:
                fast_text += f" (x{ms_fast / previous[2]:.1f})"
        print(f"{n} | {slow_text} | {fast_text}")
        previous = (n, ms_slow, ms_fast)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    orders = make_orders()
    while True:
        show_menu()
        menu = input("Chọn chức năng (1-5): ")

        match menu:
            case "1":
                add_menu(orders)
            case "2":
                report_menu(orders)
            case "3":
                find_menu(orders)
            case "4":
                benchmark_menu()
            case "5":
                print("Đã chốt ca. Hẹn gặp lại!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
