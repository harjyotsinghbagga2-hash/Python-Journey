# predifined functions

# print("raj sharma")

# user-defined functions

# def greeting():  #defining a function
#     print("milind thorat")

# greeting()   #  calling a function
# greeting()   


# parameters and arguments

# def addition(a,b):  #parameters
#     print(a+b)

# addition(20,30)  #arguments
# addition(245,30)  
# addition(20,430)  
# addition(20,350)  

# def count(n):    #function calling itself is recursion
#     if n == 101:
#         return
#     print(n)  
#     count(n+1)

# count(1)    


# stack
# LIFO  last in first out

# def hello1():
#     hello2()
#     print("hello 1")

# def hello2():
#     hello3()
#     print("hello 2")

# def hello3():
#     hello4()
#     print("hello 3")

# def hello4():
#     print("hello 4")    

# hello1()


# def palindrome (n):
#     rev=0
#     copy=n
#     while n>0:
#         rev = rev*10+n%10
#         n=n//10
#     if rev == copy:
#         print(f"{copy} is a palindrome") 
#     else:
#         print("not palindrome") 
# palindrome(9)

# a=56
# for i in range (2,a):
#     if a%i==0:
#         print("not prime")
#         break
# else:
#     print("prime") 



# def prime_checker(n):
#     for i in range(2,n):
#         if n%i==0:
#             return"not a prime"
#     return"prime"

# print(prime_checker(57))    
# print(prime_checker(29))    
# print(prime_checker(72))    
# print(prime_checker(59))    
# print(prime_checker(45))    


# def hello(a,b,c):
#     print(a+b+c)

# hello (45,c=89,b=67) 

# # you can define the parameters before providing the values and they are known as keyword arguments
# # you cannot provide positional arguments after a keyword argument

# def reg(money,name,number="none"):
#     print(money)
#     print(name)
#     print(number)

# reg(78245,"Miland")


# default wle parameters last me likhenge always
# we can give default values to our parameters & we cannot create a normal parameter after default parameter


# import random

# original = random.randint(1,100)
# tries=0
# while True:
#     tries+=1
#     if tries == 8:
#         print(" you loser gay")
#         break
#     print(f"try-{tries}")
#     guess= int(input("guess the number :- "))

#     if original == guess:
#         print(f"you won in {tries} tries")
#         break
#     elif guess < original:
#         print("go a bit higher")
#     elif guess > original:
#         print("go a bit lower")


import random

# original = random.randint(1,3)
# stone=1
# paper=2
# scissor=3
# while True:
#     play= int(input("stone=1, paper=2, scissor=3 choose any one:-"))
#     if play>3 or play<0:
#         print("invalid choice ")
#         break
#     print(f"computer chose {original}")
#     if original==play:
#         print("it's a tie")
#         break
#     elif play>3 or play<0:
#         print("invalid choice ")
#         break
#     elif original!=play:
#         if (original==1 and play ==3) or (original==2 and play==1) or (original==3 and play==2):
#             print("computer wins")
#             break
#         else:
#             print("you win")
#             break        
    
    
import random

comp = random.randint(1,3)
comp_score=0
your_score=0

while True:
    
    if your_score==5:
        print("you won the game , congratulations")
        break
    if comp_score==5:
        print("computer won the game")
        break
        
    you= int(input("press 1 for rock, 2 for paper and 3 for scissors:-"))
    if you>3 or you<1:
        print("invalid input, choose again")
        continue
    
    comp = random.randint(1,3)
    
    if (you==1 and comp==3) or (you==2 and comp==1) or (you==3 and comp==2):
        your_score+=1
        print(f"you won this round\ncurrent score-you-{your_score} and comp-{comp_score}")

    elif you==comp:
        print("tie")

    else:
        comp_score+=1
        print(f"computer wins\ncurrent score-you-{your_score} and comp-{comp_score}")

# UI FRONTEND STREAMLIT