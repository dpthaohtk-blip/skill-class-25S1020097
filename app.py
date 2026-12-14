HOC_PHI = 8000
lop = [
{"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
{"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
{"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]
def dang_ky(ma_lop, ma_sv):
    for thong_tin_lop in lop:
        if thong_tin_lop["ma"] == ma_lop:
            danh_sach = thong_tin_lop["ds_sv"]
            if len(danh_sach) >= thong_tin_lop["si_so"] or ma_sv in danh_sach:
                return False
            danh_sach.append(ma_sv)
            return True
    return False
def xem_lop():
    tong_so_luot = 0

    for thong_tin_lop in lop:
        so_da_dang_ky = len(thong_tin_lop["ds_sv"])
        print(
            f'{thong_tin_lop["ma"]} - {thong_tin_lop["ten"]} - '
            f'{so_da_dang_ky}/{thong_tin_lop["si_so"]}'
        )
        tong_so_luot += so_da_dang_ky

    return tong_so_luot * HOC_PHI
def chuyen_lop(ma_sv, lop_cu, lop_moi):
pass
if __name__ == "__main__":
print("Đăng ký lớp kỹ năng")