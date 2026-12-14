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
    if lop_cu == lop_moi:
        return False
    tim_lop_cu = None
    tim_lop_moi = None
    for l in lop:
        if l["ma"] == lop_cu:
            tim_lop_cu = l
        if l["ma"] == lop_moi:
            tim_lop_moi = l
    if tim_lop_cu is None or tim_lop_moi is None:
        return False
    if ma_sv not in tim_lop_cu["ds_sv"]:
        return False
    if len(tim_lop_moi["ds_sv"]) >= tim_lop_moi["si_so"] or ma_sv in tim_lop_moi["ds_sv"]:
        return False
    tim_lop_cu["ds_sv"].remove(ma_sv)
    tim_lop_moi["ds_sv"].append(ma_sv)
    return True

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
if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print(dang_ky("L01", "SV01"))  # True
    print(dang_ky("L01", "SV01"))  # False
    print(dang_ky("L99", "SV02"))  # False
    print(chuyen_lop("SV01", "L01", "L02"))  # True
    print(chuyen_lop("SV01", "L01", "L02"))  # False (khong con o L01)
    tong_hoc_phi = xem_lop()
    print("Tổng học phí:", tong_hoc_phi)