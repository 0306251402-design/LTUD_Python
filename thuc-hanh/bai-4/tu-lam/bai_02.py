try:
    age = int(input("Nhap so tuoi :"))
    if age < 0 :
        print("Tuoi khong hop le")
    elif age > 18:
        print("Truong thanh")
    else:
        print("Chua truong thanh")
except ValueError:
    print("Can nhap so nguyen")