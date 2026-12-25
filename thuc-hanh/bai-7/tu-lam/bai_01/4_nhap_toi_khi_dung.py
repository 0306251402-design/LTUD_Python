dem = 0
tong = 0

diem = float(input())

while diem != -1:
    if 0 <= diem <= 10:
        tong = tong + diem
        dem = dem + 1

    diem = float(input())

print(dem)

if dem > 0:
    print(f"{tong / dem:.2f}")
else:
    print("Khong co")