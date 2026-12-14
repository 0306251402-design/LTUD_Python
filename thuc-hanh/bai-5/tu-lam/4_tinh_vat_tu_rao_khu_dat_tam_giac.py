import math


def la_tam_giac(a,b,c):
    if a >= 0 and b >= 0 and c >= 0 and a + b > c and a + c > b and b + c > a:
        return True
    else:
        return


def tinh_khu_dat(a,b,c):
    p = (a + b + c) /2
    s = math.sqrt(p * (p - a ) * (p- b) * (p - c))
    return s


def tinh_so_cuon(chu_vi , do_dai_cuon = 10):
    return math.ceil(chu_vi/do_dai_cuon)


a = float(input("nhap a :"))
b = float(input("nhap b :"))
c=  float(input("nhap c :"))

check = la_tam_giac(a,b,c)
if check:
    print("la tam giac")
    tong = (a+b+c)
    print(f"{tong:.2f}")
else:
    print("khong la tam giac")

cvdt = tinh_khu_dat(a,b,c)
print(f"{cvdt:.2f}")

sc = tinh_so_cuon(tong)
print("so cuon can mua : " ,sc)