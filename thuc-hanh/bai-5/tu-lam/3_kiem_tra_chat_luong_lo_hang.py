
def phan_tich_lo_hang(tong_so, so_loi):
    so_dat = tong_so - so_loi
    ti_le_loi = so_loi / tong_so * 100
    dat_yeu_cau = ti_le_loi <= 5

    return so_dat, ti_le_loi, dat_yeu_cau


tong_so = int(input())
so_loi = int(input())

a, b, c = phan_tich_lo_hang(tong_so, so_loi)

print(a)
print(f"{b:.2f}%")

if c:
    print("Đạt yêu cầu")
else:
    print("Không đạt yêu cầu")
