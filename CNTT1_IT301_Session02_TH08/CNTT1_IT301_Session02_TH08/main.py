"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    if len(vouchers)==0:
         raise ValueError("Danh sách voucher trống")
    while True:
            choice = str(input("""1. toàn bộ kèm tổng giá trị;
2. k voucher phát gần nhất (mới nhất trước)
3. Quay lai menu chinh
lua chon cua ban: """)).strip()
            if not (choice.isdigit()):
                print("Can phai chon so nguyen tu 1 den 5")
            decision = int(choice)
            match decision:
                case 1:
                    for i in range(len(vouchers)):
                        print(vouchers[i])
                    print(f"Tong gia tri: {total_value(vouchers):,} đ")
                case 2:
                    k = input("Nhap so k: ").strip()
                    if not(k.isdigit()) or k=="" or int(k)<=0:
                        print("k can la mot so nguyen duong")
                    num = int(k)
                    if num > len(vouchers):
                        print(f"k can nam trong khoang tu 1 den {len(vouchers)}")
                    lst = sorted(vouchers,reverse=True)
                    print(lst[:2])
                case 3:
                    print("Dang quay lai menu chinh")
                    break
                case _:
                    print("Can phai chon so nguyen tu 1 den 5")

def add_voucher(vouchers):
    code = input("Nhap ma voucher: ").strip()
    value = input("Nhap gia tri cho voucher: ").strip()
    try:
          issue(vouchers,code,value)
    except ValueError as a:
         print("Lỗi:",a )

def duplicate_menu(vouchers):
    if len(vouchers)==0:
        raise ValueError("Danh sách voucher trống")
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    while True:
                choice = str(input("""1. in Mã trùng;
    2. In ma khong bi trung
    3. Quay lai menu chinh
    lua chon cua ban: """)).strip()
                if not (choice.isdigit()):
                    print("Can phai chon so nguyen tu 1 den 5")
                decision = int(choice)
                match decision:
                    case 1:
                        lst = find_duplicates_v1(vouchers)
                        for i in lst:
                             print(f"Mã trùng: {i[0]} ({i[1]} lần)")
                    case 2:
                        check = []
                        lst = find_duplicates_v1(vouchers)
                        for i in range(len(vouchers)):
                                if vouchers[i][0] not in lst:
                                     check.append(vouchers[i][0])
                        print(f"Mã không trùng: {check}")
                    case 3:
                        print("Dang quay lai menu chinh")
                        break
                    case _:
                        print("Can phai chon so nguyen tu 1 den 5")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    rows = benchmark([1000, 2000, 4000])
    print(f"{'n':>8} | {'Giải pháp 1 (ms)':>18} | {'Giải pháp 2 (ms)':>18}")
    print("-" * 50)
    for n, ms_v1, ms_v2 in rows:
        n_str = f"{n:,}".replace(",", ".")
        print(f"{n_str:>8} | {ms_v1:>18.4f} | {ms_v2:>18.4f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    while True:
            show_menu()
            choice = str(input("Choice: ")).strip()
            if not (choice.isdigit()):
                print("Can phai chon so nguyen tu 1 den 5")
            decision = int(choice)
            match decision:
                case 1:
                    view_menu(make_vouchers())
                case 2:
                    add_voucher(make_vouchers())
                case 3:
                    duplicate_menu(make_vouchers())
                case 4:
                    benchmark_menu()
                case 5:
                    print("Thanks for using")
                    break
                case _:
                    print("Can phai chon so nguyen tu 1 den 5")


if __name__ == "__main__":
    main()
