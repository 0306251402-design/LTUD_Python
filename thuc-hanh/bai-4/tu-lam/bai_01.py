try:
    n = int(input("Nhap so nguyen :"))
    if n % 2 ==0 and -n % 2 ==0:
        print("chan")
    else:
        print("Le")
except ValueError:
        print("Can Nhap so nguyen")