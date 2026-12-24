n = int(input("Nhap so nguyen khong am :"))
if n < 0:
    print("vui long nhap so nguyen khong am !")
else:
    dem = 0
    if n == 0:
        
        dem = 1

while(n > 0):
   dem = dem + 1
   n//=10

print(dem)
