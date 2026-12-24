from math import pow
n = int(input("Nhap so nguyen khong am :"))
if n < 0:
    print("vui long nhap so nguyen khong am !")

tong = 0
while(n != 0):
    tong += pow(n,2)
    n-=1

print(int(tong))

