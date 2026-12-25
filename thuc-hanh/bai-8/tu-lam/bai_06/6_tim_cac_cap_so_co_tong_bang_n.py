n = int(input("Nhap n tu 0 den 20: "))

if 0 <= n <= 20:
    dem = 0

    for a in range(1, n + 1):
        for b in range(1, n + 1):
            if a < b and a + b == n:
                print(a, b)
                dem += 1

    if dem == 0:
        print("khong co")
else:
    print("Vui long nhap n tu 0 den 20")