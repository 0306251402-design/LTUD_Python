n = int(input("Nhap so nguyen khong am : "))
if n < 0 :
    print("vui long nhap so nguyen khong am !")

for i in range(1,n + 1):
    if i <= n and i % 3 == 0:
        print(i ,  end=" ")
    else:
        print("khong co")
        
   