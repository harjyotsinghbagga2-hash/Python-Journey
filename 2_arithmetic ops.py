# operators
# aritnmetic operators 
# logical operators
# comparison operators
# assignment operators  (a=10 , b=20 , a*=b short hand op)
# bitwise operators
# membership operators
# identity operators


# arithmetic operators
#(+,-,*,/,//,**,%)
# % is modulus which gives us remainder
# // is float division which gives us only integer and not the value after decimal point

#you can follow them in numeric data types

a=5
b=2

print(a%b)

print((23-20)+45)

p=10000
r=15
t=3 
print((p*r*t)/100)

d = (p*(1+(r/100))**t)
print(d)
print(f"your compound interest is {d-p}")

#a="12"
#b=34.6
#print(a+b)

p=float(input("apna principal bta -"))
r=float(input("apna rate bta -"))
t=int(input("apna time bta -"))
    
print(f"your simple interest is { (p*r*t)/100} rs ")



