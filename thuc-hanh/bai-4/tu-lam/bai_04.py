try:
    point = float(input("Nhap diem so :"))
    if point >= 0 and point <= 100:
        print("Diem hop le ")
        if point >= 90:
            print("xuat sac")
        elif point >= 80 and point < 90:
            print("Gioi")
        elif point >= 70 and point < 80:
            print("kha")
        elif point >= 50 and point < 70:
            print("trung binh")
        else:
            print("yeu")
    else:
        print("Diem khong hop le")        
except ValueError:
    print("Can nhap so")