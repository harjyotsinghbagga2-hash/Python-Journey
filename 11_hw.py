# # 1 squares
# i=1
# while i<=10:
#     print(i**2)
#     i+=1

# 2 multiples of 3

# n=1
# while n<=10:
#     print(n*3)
#     n+=1

# 3 negative no

# while True:
#     n=int(input("Enter a number:- "))
#     print(n)
#     if n<0:
#         print("this is a negative number")
#         break

# 4 string

# a="Python"
# i=0
# while i< len(a):
#     print(a[i])
#     i+=1

# 5 total

# sum=0
# count=1
# while count<=5: 
#     a=int(input("enter a number:-"))
#     sum+=a
#     count+=1

# print(f"total = {sum}")
      
# 6 even sum

# sum=0
# i=1
# while i<=20:
#     i+=1
#     if i%2==0:
#         sum+=i    
# print(sum)

# 7 count
# c1=0
# c2=0
# while True:
#     n=int(input("Enter a number:- "))
#     if n>0:
#         c1+=1
#     elif n<0:
#         c2+=1
#     else:
#         break

# print(f"Number of positive values are {c1}")            
# print(f"Number of negative values are {c2}")            

# 8 prime

# n=int(input("Enter a number"))
# count=0
# i=1
# while i>1:
#     if n%i==0:
#         count+=1 
#     i+=1    
        
# if count==1:
#     print("Prime")
# else:
#     print("not Prime")

# 9 reverse

# n=int(input("Enter a number"))
# while n>0:
#     last=n%10
#     print(last)
#     n//10



# n=int(input("enter your number:- "))
# count=0
# i=1
# while i<=n:
#     if n%i==0:
#         count+=1
#     i+=1

# if count==2:
#     print("the number is prime")
# else:
#     print("not prime")    

n=int(input("enter your number:- "))
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n=n//10


print(rev)    

