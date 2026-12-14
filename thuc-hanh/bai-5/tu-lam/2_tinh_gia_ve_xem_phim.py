
def tinh_gia_ve(tuoi , ja_goc = 80000):
    if tuoi < 12:
        return ja_goc - (ja_goc * 50 //100)
    elif tuoi >= 60:
        return ja_goc - (ja_goc * 70 // 100)
    else:
        return ja_goc


age = int(input("Nhap so tuoi :"))
gia_goc = int(input("Nhap gia goc :"))

giave = tinh_gia_ve(age)
giagoc = tinh_gia_ve(age,gia_goc)
print("gia ve :" , giave)
print("gia ve :" , giagoc)

    