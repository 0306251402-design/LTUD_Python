import math
def la_hinh_tam_giac(a,b,c):
    if a+b >c and a+c > b and b+c >a :
        return "True"
    else:
        return "False"
    

def tinh_tam_giac(a,b,c):
    P = (a+b+c)
    p = P/2
    s = math.sqrt(p*(p-a) * (p-b) * (p-c))
    return  P,s


