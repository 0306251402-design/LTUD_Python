import random
def may_chon():
    kq =random.choice(["keo" , "bua" , "bao"])
    return kq

def xac_dinh_ket_qua(nguoi,may):
    if nguoi == "keo" and may_chon() == "keo":
        return "hoa"
    elif nguoi == "keo" and may_chon() == "bua":
        return "thua"
    elif nguoi == "keo" and may_chon() == "bao":
        return "thang"
    elif nguoi == "bua" and may_chon() == "keo":
        return "thang"
    elif nguoi == "bua" and may_chon() == "bua":
        return "hoa"
    elif nguoi == "bua" and may_chon() == "bao":
        return "thua"
    elif nguoi == "bao" and may_chon() == "keo":
        return "thua"
    elif nguoi == "bao" and may_chon() == "bua":
        return "thang"
    else:
        return "hoa"


nguoi = input("Nhap keo , bua , bao :")
may_chon()
kq =xac_dinh_ket_qua(nguoi,may_chon())
print("ket qua :" , kq)