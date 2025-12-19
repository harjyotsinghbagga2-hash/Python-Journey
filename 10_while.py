# n = 1234
# while n > 0:
#     last = n%10
#     print(last)
#     n = n //10


# n= 4567
# while n>0:
#     last=n%10
#     print(last)
#     n=n//10
    
# for loop range me chlti h
# while loop condition pe chlti h koi range ni hoti aur comparision operators use hote hn

# i=1
# while i <=5:           initialization
#     print("hello raj")    block
#     i=i+1               increment

# i=1
# while i<=10:
#     print(i)
#     i+=1

# i=10
# while i >=1:
#     print(i)
# #     i-=1

# while True:
#     n=int(input("enter a number"))
#     print(n)
#     if n==0:
#         print("while loop breaks")
#         break


# you have to take an input until you found a number which is divisible by both 3 and 5

# while True:
#     n= int(input("enter your number"))
#     if n%15==0:
#         print(f"{n} is divisible by both 3 and 5")
#         break

# n1=int(input("enter your first number"))
# n2=int(input("enter your second number"))

# smaller=0
# if n1<n2:
#     smaller=n1
# else:
#     smaller=n2

# hcf=1
# for i in range(1,smaller+1):
#     if n1%i==0 and n2%i==0:
#         hcf=i
# print(hcf)

# n1=int(input("enter your first number"))
# n2=int(input("enter your second number"))

# smaller=0
# if n1<n2:
#     smaller=n1
# else:
#     smaller=n2
# for i in range(smaller,0,-1):
#     if n1%i==0 and n2%i ==0:
#         print(i)
#         break
        

# for i in range(1,6):
#     print(i*"*")      
#     # (i*"*,end ='')    isse same line me saare stars aa jaenge
    
# fibonacci series

# a=0
# b=1
# n=(int(input("enter series:")))
# for i in range (n):
#     print(a)
#     a,b=b,a+b
# or  c=a+b
#     a=b
#     b=c


# armstrong number

# n=int(input("enter a number"))
# copy=n
# sum=0
# while n>0:
#     digits=n%10
#     sum=sum+digits**3
#     # print(digits)
#     n=n//10
# if sum==copy:
#     print("Armstrong number")
# else:
#     print("not an armstrong number") 

# palindrome

a=1321
rev=0
copy=a
while a >0:
    rev=rev*10+a%10
    a=a//10
if copy==rev:
    print("Palindrome")
else:
    print("Not Palindrome")


