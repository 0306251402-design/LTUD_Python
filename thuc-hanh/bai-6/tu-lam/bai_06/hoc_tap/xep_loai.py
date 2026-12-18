def xeploai(diem):
    if diem >= 8.0:
        return "Gioi"
    elif diem >= 6.5 and diem < 8:
        return "Kha"
    elif diem >= 5 and diem < 6.5:
        return "Trung Binh"
    else:
        return "Chua dat"