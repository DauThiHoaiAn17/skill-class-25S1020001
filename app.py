HOC_PHI = 20000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    for l in lop:
        if l["ma"] == ma_lop:
            if len(l["ds_sv"]) >= l["si_so"] or ma_sv in l["ds_sv"]:
                return False
            l["ds_sv"].append(ma_sv)
            return True
    return False


def xem_lop():
    tong_sv = 0
    for l in lop:
        so_dk = len(l["ds_sv"])
        tong_sv += so_dk
        print(f"{l['ma']} - {l['ten']}: {so_dk}/{l['si_so']}")
    return tong_sv * HOC_PHI

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print(dang_ky("L01", "SV01"))  # True
    print(dang_ky("L01", "SV01"))  # False (trung)
    print(dang_ky("L99", "SV02"))  # False (lop khong ton tai)    if __name__ == "__main__":
if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print(dang_ky("L01", "SV01"))  # True
    print(dang_ky("L01", "SV01"))  # False
    print(dang_ky("L99", "SV02"))  # False
    tong_hoc_phi = xem_lop()
    print("Tổng học phí:", tong_hoc_phi)