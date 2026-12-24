import math
def la_so_chinh_phuong(n):
    if n == math.sqrt(n) :
        return True
    else:
        return False
    
n = int(input("nhap n :"))
if la_so_chinh_phuong(n):
    print("True")
else:
    print("False")