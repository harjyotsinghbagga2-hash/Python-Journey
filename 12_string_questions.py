s="rajisgay"

# transformation

print(s.upper())
print(s.lower())
print(s.capitalize())

s="ameeriraj"
print(len(s))
print(s.upper())
a=s
print(a)
a=s[::-1]
print(a)
a=s[:7]
print(a)

# uppercase at the end
d="LHIjSJsidn"
b=""
c=""
for i in d:
    if i.islower():
        b+=i
    else:
        c+=i
print(b+c)
# .isalpha,.isdigit

str="fv5&&%5412(rlpm3h)"
char=0
dig=0
symbol=0
for i in str:
    if i.isalpha():
        char+=1
    elif i.isdigit():
        dig+=1
    else:
        symbol+=1
print(char,dig,symbol)     

         
# compare without inbuilt function
a="niggaMilind"
d="niggaMilind"
if len(a)!=len(d):
    print("unequal")
else:
    for i in range(len(a)):
        if a[i]!=d[i]:
            print("unequal")
            break
        else:
            print("equal")

# palindrome

a="asdsa"
b=a[::-1]
if a==b:
    print("raj 10 rs and milind blackhole")
    last=len(a)-1
for i in  range(len(a)//2):
    if a[i]!=a[last]:
        print("nope")
        break
    last-=1
else:
    print("palindrome")

