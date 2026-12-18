import hoc_tap.tinh_diem
import hoc_tap.xep_loai
a = float(input("a :"))
b = float(input("b :"))
c = float(input("c :"))
if a >= 0 and a <= 10 and b >=0 and b <= 10 and c >= 0 and c<=10:
    dtb = hoc_tap.tinh_diem.tinh_trung_binh(a,b,c)
    print(f"{dtb:.2f}")
    xeploai = hoc_tap.xep_loai.xeploai(dtb)
    print(xeploai)