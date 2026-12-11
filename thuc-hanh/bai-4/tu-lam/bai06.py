try:
    a = float(input())
    b = float(input())
    c = float(input())
    if a >= 0 and b >= 0 and c>=0:
        if a+b > c and a + c > b and b + c > a:
            print("Hop le")
            if a == b == c:
                print("tam giac deu")
            elif  (a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2) and (a == b or b == c or a == c):
                print("tam giac vuong can")
            elif a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2:
                print("tam giac vuong")
            elif a == b or b == c or a == c:
                print("tam giac can")
            else:
                print("tam giac thuong")
        else:
            print("Khong hop le")
    else:
        print("khong phai tam giac")
except ValueError:
    print("Can nhap so") 
