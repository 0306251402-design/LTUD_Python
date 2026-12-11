try:
    a = float(input())
    b = float(input())
    c = float(input())
    if a >= 0 and b >= 0 and c>=0:
        print("ba canh hop le")
        if a+b > c and a + c > b and b + c > a:
            print("Hop le")
        else:
            print("Khong hop le")
except ValueError:
    print("Can nhap so") 
