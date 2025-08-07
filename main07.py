#1
a = int(input("sonni kiriting:"))
if a > 0:
    print("Siz kiritgan son musbat")
elif a == 0:
    print("Siz kiritgan son 0 ga teng")
else:
    print("Siz kiritgan son manfiy")
#2
a = int(input("Yoshingizni kiriting:"))
if a >= 18:
    print("Siz balog'at yoshiga yetgansiz")
elif a <= 18:
    print("Siz balog'at yoshiga yetmagansiz")
#3
a = int(input("Birinchi sonni kiriting:"))
b = int(input("Ikkinchi sonni kiriting:"))
if a > b:
    print("Birinchi son katta")
elif a < b:
    print("Ikkinchi son katta")
else:
    print("Ikkala son ham teng")
#4
a = int(input("Bahoingizni kiriting:"))
if a == 5:
    print("A'lo")
elif a == 4:
    print("Yaxshi")
else:
    print("Juda yomon")
#5
a = int(input("loginingizni kiriting:"))
if a == 1313373:
    print("Xush kelibsiz")
elif a != 1313373:
    print("login noto'g'ri")