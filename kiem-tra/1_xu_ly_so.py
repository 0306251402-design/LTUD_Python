try:
    n = int(input("Nhap so nguyen duong n co ba chu so :"))
    if n < 0:
        print("Du lieu khong hop le !")
    else:
        so_ban_dau = n
        a = n % 10
        b = n // 10 % 10
        c = n // 100 % 10
        so_dao = a * 100 + b * 10 + c
        tong = a + b + c
        print (so_dao)
        print(tong)
        if so_dao == so_ban_dau :
            print("True")
        else:
            print("False")
        armstrong = (a * 3) + (b * 3) + (c * 3)
        if armstrong == so_ban_dau:
            print("True")
        else:
            print("False")
except ValueError:
    print("Du lieu khong hop le !")