#24331A05E2
#This program finds the maximum and minimum among three numbers.
a=int(input("enter the first number : "))
b=int(input("enter the second number : "))
c=int(input("enter the third number : "))
if a>b and a>c :
    print(a,"is the maximum amongst the three")
elif b>a and b>c :
    print(b,"is the maximum amongst the three")
else :
    print(c,"is the maximum amongst the three")
if a<b and a<c :
    print(a,"is the minimum amongst the three")
elif b<a and b<c :
    print(b,"is the minimum amongst the three")
else :
    print(c,"is the minimum amongst the three")
