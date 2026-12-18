import lambdaa
so_phut_hoc = int(input("Nhap so phut hoc :"))
so_phut_mt = int(input("Nhap so phut muc tieu :"))
if so_phut_hoc >= 0 and so_phut_mt > 0:
    kq = lambdaa.ty_le(so_phut_hoc , so_phut_mt)
    print(f"{kq:.2f}%")

