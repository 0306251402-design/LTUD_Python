try:
    year = int(input("Nhap nam :"))
    if year < 1 :
                print("Nam khong hop le ")
    if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
        print(year , " la nam nhuan")
    else:
        print(year , " khong la nam nhuan")
    
except ValueError:
    print("Can nhap so nguyen")