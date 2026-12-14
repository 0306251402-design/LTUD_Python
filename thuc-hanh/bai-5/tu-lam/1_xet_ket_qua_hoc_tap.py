

def tinh_diem_trung_binh(diem_1 , diem_2 , diem_3):
    return (diem_1+diem_2+diem_3) / 3  

def du_dieu_kien(diem_1 , diem_2 , diem_3):
    diemtb = tinh_diem_trung_binh(diem_1 , diem_2 , diem_3)
    if diemtb >= 5 and diem_1 >= 3 and diem_2 >= 3 and diem_3 >= 3:
        return True
    else:
        return False


a = float(input("Nhap diem mon a :"))
b = float(input("Nhap diem mon b :"))
c = float(input("Nhap diem mon c :"))

DTB = tinh_diem_trung_binh(a,b,c)
print(round(DTB,2))
if du_dieu_kien(a , b , c):
    print("Dat")
else:
    print("khong dat")

