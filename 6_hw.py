# # 1. even or odd

a = int(input("Enter a number"))

if a % 2 == 0:
    print("the number is even")
else:
    print("the number is odd")

# # 2. pass or fail

a = int(input(" Enter your marks"))
if a >=40 :
    print("pass")
else:
    print("fail")


# # 3. positive, negative or zero

a= int(input(" Enter a number"))
if a > 0:
    print("the number is positive")
elif a < 0:
    print(" the number is negative")
else:
    print(" the number is zero")

# # 4. age category

a = int(input(" what is your age"))
if a<13:
    print(" you are a child")
elif a>=13 and a<=19:
    print(" you are a teenager")
else:
    print(" you are an adult")

# # 5. temperature check

x= float(input(" Enter the temperature"))
if x >= 30 :
    print("Hot day")
else:
    print("Pleasent day")


# # 6. divisibility test

a = int(input(" enter your number"))
if a%5 ==0 and a %3 ==0:
    print("divisible")
else:
    print("not divisible")

# # 7. max of three numbers

a=int(input(" enter first number"))
b=int(input(" enter second number"))
c=int(input(" enter third number"))

if a==b and b==c:
    print(" all numbers are equal")
elif a>b and a> c:
    print(f" {a} is the maximum")
elif b>a and b>c:
    print(f" {b} is the maximum")
elif c>a and c>b:
    print(f" {c} is the maximum")
elif a == b or b ==c or c==a:
    print("Two numbers are maximum" )


# # 8. login validation

a= str(input(" enter your password ----: " ))
if a =="admin123":
    print("Login successful")
else:
    print("invalid password")

# # 9. electricity bill discount

a= int(input("how many units consumed - "))
if a< 200:
    print("10% discount")
else:
    print("no discount")

# # 10. grade calculator

a= int(input(" enter your marks"))
if a >= 90 :
    print(" Grade A")
elif a >=75 and a <=89:
    print(" Grade B")
elif a>=50 and a<=74:
    print(" Grade C")
else:
    print(" Grade D")




year = int(input(" Enter a year"))
if year % 400 == 0:
     print(" leap year")
elif year % 100 != 0 and year % 4 == 0:
     print(" leap year")
else:
     print(" not a leap year")    




a=int(input("please enter a digit"))
b=int(input("please enter a digit"))
c=int(input("please enter a digit"))

if a==b==c :
    print("all are equal")
elif a==b or b==c or c==a :
    print("any two are equal")
else:
    print("all are distinct")


year=int(input("pleasw enter a year"))
if year % 400 == 0 :
    print("leap year")
elif year%4==0 and year % 100 != 0:
    print("leap year")
else:
    print("not a leap year")


a=input("enter an alphabet")
if a in "aeiouAEIOU":
    print("vowel")
else:
    print("consonent")



# Convert integer number into Binary Format

n=445
binary=""
while n>0:
    binary=str(n%2)+binary
    n=n//2
print(binary)    
    

#  Convert Binary into Integer number

n="101101001"
c=0
for i in range (len(n)):
    bit=int(n[-(i+1)])
    c+=bit*(2**i)
print(c)    





  

