n = int(input("nhap so nguyen tu 1 den 20 :"))
if n >= 1 and n <= 20:
    F = map(lambda c : c * 9 / 5 + 32 , range(0,n *5 , 5))
    for stt , f in enumerate(F , start = 1):
        print(stt,f"{f:.1f}")

