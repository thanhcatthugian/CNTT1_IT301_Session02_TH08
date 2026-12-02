"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    check_code = code_text.upper()
    lst = [10,20,50,100]
    if not(len(code_text)==8):
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số")
    if not(check_code.startswith("LZ")):
        raise ValueError("Mã voucher phải bắt đầu bằng LZ")
    if not(value_text.isdigit()) or int(value_text) not in lst:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100")
    new_vouch = [code_text,int(value_text)]
    vouchers.append(new_vouch)
    return new_vouch


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    total = 0
    for i in vouchers:
        total+=i[1]
    return total


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    lst = []
    seen = []
    codes = [i[0] for i in vouchers]
    for i in codes:
        count = codes.count(i)
        if count >=2:
            if len (lst) >0 and i not in seen or len(lst)==0:
                lst.append((i,count))
        seen.append(i)

    sorted_lst = sorted(lst, key = lambda x:x[0])
    return sorted_lst


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    counts = {}
    for i in vouchers:
        code = i[0]
        if code in counts:
            counts[code] += 1
        else:
            counts[code] = 1
    duplicates = []
    for code in counts:
        if counts[code] >= 2:
            duplicates.append((code, counts[code]))
    sorted_duplicates = sorted(duplicates, key=lambda x: x[0])
    return sorted_duplicates


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    result = []
    for n in sizes:
        vouchers = make_big_vouchers(n)
        
        sec1 = timeit.timeit(lambda: find_duplicates_v1(vouchers), number=number)
        ms1 = (sec1 / number) * 1000
        
        sec2 = timeit.timeit(lambda: find_duplicates_v2(vouchers), number=number)
        ms2 = (sec2 / number) * 1000
        
        result.append((n, ms1, ms2))
    return result
