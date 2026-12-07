vnd = 5000
hour = int(input("nhap so gio nguyen :"))
if hour <= 0:
    print("so gio khong hop le ")
elif hour >= 1 and hour <= 2:
    print(vnd)
elif hour >= 3:
    vnd = vnd + 2000
    print(vnd)
else:
    print("So gio khong hop le")