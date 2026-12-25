m = int(input("Nhap so muc tieu m: "))
n = int(input("Nhap so nguyen n > 0: "))

if n > 0:
    so_chon = int(input())
    khoang_cach = abs(so_chon - m)

    for i in range(1, n):
        x = int(input())
        kc = abs(x - m)

        if kc < khoang_cach:
            so_chon = x
            khoang_cach = kc

    print(so_chon)
    print(khoang_cach)
else:
    print("n phai lon hon 0")