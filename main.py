"""Chương trình menu dòng lệnh gợi ý combo GrabFood. Chạy: python main.py"""
from combo import make_menu, money, parse_budget, count_combos_v1, count_combos_v2, best_combo, benchmark

SIZES = (16, 18, 20)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GRABFOOD - CƠM TẤM PHÚC LỘC THỌ =====")
    print("1. Xem thực đơn")
    print("2. Gợi ý combo sát ngân sách")
    print("3. Đếm số combo trong ngân sách")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    menu = make_menu()
    prices = [m[2] for m in menu]

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            if choice == "1":
                for code, name, price in menu:
                    print(f"{code} | {name} | {money(price)}")

            elif choice == "2":
                budget = parse_budget(input("Ngân sách (đồng): "))
                combo = best_combo(menu, budget)

                if not combo:
                    print("Không có món nào vừa ngân sách.")
                else:
                    total = sum(m[2] for m in combo)
                    names = ", ".join(m[1] for m in combo)
                    print(f"Combo {money(total)} ({len(combo)} món): {names}")

            elif choice == "3":
                print("1. Giải pháp 1  2. Giải pháp 2")
                solution = input("Chọn giải pháp: ").strip()

                if solution not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue

                budget = parse_budget(input("Ngân sách (đồng): "))

                if solution == "1":
                    result = count_combos_v1(prices, budget)
                else:
                    result = count_combos_v2(prices, budget)

                print(f"Có {result} combo trong {money(budget)}.")

            elif choice == "4":
                print("số món | giải pháp 1 (ms) | giải pháp 2 (ms)")

                for n, t1, t2 in benchmark(SIZES):
                    print(f"{n} | {t1:.3f} | {t2:.3f}")

            elif choice == "5":
                print("Chúc ngon miệng!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()