HOC_PHI = 8000
lop = [
{"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
{"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
{"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]
def dang_ky(ma_lop, ma_sv):
pass
def xem_lop():
pass
def chuyen_lop(ma_sv, lop_cu, lop_moi):
    thong_tin_cu = None
    thong_tin_moi = None

    for thong_tin_lop in lop:
        if thong_tin_lop["ma"] == lop_cu:
            thong_tin_cu = thong_tin_lop
        if thong_tin_lop["ma"] == lop_moi:
            thong_tin_moi = thong_tin_lop

    if thong_tin_cu is None or thong_tin_moi is None:
        return False

    ds_cu = thong_tin_cu["ds_sv"]
    ds_moi = thong_tin_moi["ds_sv"]

    if ma_sv not in ds_cu:
        return False
    if len(ds_moi) >= thong_tin_moi["si_so"] or ma_sv in ds_moi:
        return False    

    ds_cu.remove(ma_sv)
    ds_moi.append(ma_sv)
    return True
if __name__ == "__main__":
print("Đăng ký lớp kỹ năng")