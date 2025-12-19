# if-else problems

#  1 job eligibility

# age= int(input("enter your age"))
# experience= float(input("enter your experience"))
# qualification= input(" enter your qualification")

# if age>= 18 and experience >= 2 and qualification == "Graduate":
#     print("Eligible for job")
# else:
#     print("not eligible")

# 2 triangle type checker

# side1 = float(input("enter first side"))
# side2 = float(input("enter second side"))
# side3 = float(input("enter third side"))

# if side1 == side2 == side3:
# #     print("equilateral triangle")
# # elif side1 == side2 or side2 == side3 or side3 == side1 :
# #     print("isoceles triangle")
# # else:
# #     print("scalene triangle")

# # 3 shopping bill 

# # amount = int(input("tell your total shopping amount"))
# # if amount >= 5000:
# #     discount = amount*(20/100)
# #     total_amount= amount- discount
# #     print(" after 20% discount your amount is --", total_amount)
# # elif amount > 2999 and amount < 5000:
# #     discount = amount*(10/100)
# #     total_amount= amount- discount
# #     print(" after 10% discount your amount is --", total_amount)    
# # elif amount >999 and amount<3000:
# #     discount = amount*(5/100)
# #     total_amount= amount- discount
#     # print(" after 5% discount your amount is --", total_amount)
# # else:
# #     print(" no discount")

# # 4 result

# # m = int(input("enter your 1 marks"))
# # s = int(input("enter your 2 marks"))
# # e = int(input("enter your 3 marks"))
# # f = int(input("enter your 4 marks"))
# # b = int(input("enter your 5 marks"))
# # total = m + s + e + f + b
# # if m<33 or s<33 or e<33 or f<33 or b < 33:
# #     print("you are fail")   
# # elif (total)/5 >= 80:
# #     print("distinction")
# # elif (total)/5 >= 60 and total/5 <80:
# #     print("first division")
# # elif total/5 >44 and total/5<60:
# #     print("second division")
# # else:
# #     print("third division")


# # 5 atm

# amount = int(input("enter your withdrawal amount"))
# balance= int(input("enter your current balance"))
# remaining = balance- amount
# if amount%100!= 0:
#     print("enter amount in multiples of 100")
# elif amount>balance:
#     print("insufficient balance")
# else:
#     print("withdrawal successsful and your remaining balance is ---", remaining )
    
    
# 6 internet data  
                  
# data= float(input("enter your data usage in GB :  "))
# if data < 1:
#     print("basic plan")
# elif data>=1 and data <= 2.5:
#     print("standard plan")
# elif data > 2.5 and data<=5:
#     print("premium plan")
# else:
#     print("ultra plan")

# 7 leap year

# year = int(input("enter an year"))
# if year%400 == 0:
#     print("Leap year")
# elif year%100 == 0:
#     print("not a leap year")
# elif year%4 ==0 :
#     print("Leap year")
# else:
#     print("Not a leap year")

# 8 password

# password = input("enter your password")
# if password == "code123":
#     otp = int(input("enter your otp"))
#     if otp == 5678:
#         print("login successful")
#     else:
#         print("invalid otp")
# else:
#     print("invalid password")


#  For loop - problems

# 1 print 1 to 10

# for c in range(1,11):
#     print(c)

# # 2 print odd numbers from 1 to 20

# for bagga in range(1,21,2):
#     print(bagga)
# # for i in range(1,21)  
#     # if i % 2 != 0:
#         # print (i))


# # 3 take a number N and print sum of numbers from 1 to N
# assignment op   


# n = int(input("please enter a number"))
# total=0
# for i in range(1,n+1):
#     total+=i
# print(total)

# # # 4 table of 10

# # for raj in range(1,11):
# #     print("10 *",raj,"=",raj*10)


# n= int(input("what table you want"))
# for i in range(1,11):
    # print(f"{n} x {i} = {n*i}")


# n = int(input("enter your number"))
# s1 = 0
# s2 = 0

# for i in range (1,n+1):
#     if i%2 != 0:
#         s1 += i
#     else:
#         s2 += i
# print(f"sum of even numbers is {s2}")
# print(f"sum of odd numbers is {s1}")
          

# n = int(input("enter your number"))
# for i in range(1,n+1):
#     print("hello world")


# n= int(input("enter your number"))
# for i in range(n,0,-1):
#     print(i)

# n = int(input("enter your number"))
# d=1
# for i in range(n,0,-1):
#     d=d*i
# print(f"{d} is the factorial of {n}")


# n = int(input("enter your number"))
# s=int(input("tell your starting point"))
# for i in range(s,n+1):
#     if i%3 == 0 or i%5 == 0:
#         print(i)

# n= int(input("enter your number"))
# for i in range(1,n+1):
#     if n%i==0:
#         print(i)
    #   factors of a number n  


# n= int(input("enter your number"))
# sum=0
# for i in range(1,n):
#     if n%i==0:
#         sum+=i
# print(sum)








