def la_so_nguyen_to(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


try:
    n = int(input("Nhap so nguyen tu 0 den 1000: "))

    if 0 <= n <= 1000:
        dem = 0
        tong = 0

        for i in range(2, n + 1):
            if la_so_nguyen_to(i):
                dem += 1
                tong += i

        print(dem)
        print(tong)
    else:
        print("Vui long nhap tu 0 den 1000")

except ValueError:
    print("Can nhap so nguyen")