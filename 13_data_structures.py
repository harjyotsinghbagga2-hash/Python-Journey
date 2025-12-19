# # data structures

# # list
# # set
# # tuple
# # dictionary

# # List

# a=[988]
# print(type(a))


# # heterogenous nature - you can store multiple datatypes at the same time
# l= [100,"bagga",True,print()]

# #  ordered data structure - you can access values using indexing cause your data structure is ordered

# a = [10,20,30,40,50]

# print(a[3])

# # mutable nature - you can change any elements inside your data structure

# p=[58,64,95,147,526]

# p[2]=69
# print(p)

# # Methods

# o = [23,98]

# o.append(34)
# o.pop(0)       ek value hta dega jo 0 index pe hogi aur usko dusre variable me save kr dega

# print(o)

# print(dir(list))
# help(list)

# a=[45,65,87,]
# a.clear
# print(a)

# a=[45,85,42,623,44]
# b=a

# b[0]=1234
# print(a)

# a=[45,85,42,623,44,45,45,45]
# b=a
# b=a.copy()
# b=a.count(45)
# # b=a.index(42)
# b=a.insert(3,29)      #third index me 29 chla jaega

# print(b)


# a=[34,56,78]
# b=a.pop(1)
# b=a.remove(34)
# print(a)
# reverse
# sort

# a=[45,67,89,9,87,655,4]
# a.sort(reverse=True)
# print(a)

#  substack----for ai research papers

#  how to create a list

# y= int(input("how many elements you want:- "))
# l=[]
# for i in range(y):
#     z=int(input("tell your elements:- "))
#     l.append(z)

# print(l)

# a=[10,20,30,40,50]
# for i in a:                only accessing values
#     print(i)
      
# for i in range(len(a)):
#     print(f"{i},{a[i]}")       accessing both values and index


# print the sum of all the elements

# a=[10,20,30,40,50]
# s=0
# for i in range(len(a)):
#     s+=a[i]
# print(s)

# a=[10,20,30,40,50]
# s=0
# for i in a:
#     s+=i
# print(s)

# a=[1,2,3,4,5]
# s_odd=0
# s_even=0
# for i in a:
#     if i%2==0:
#         s_even+=i
#     else:
#         s_odd+=i

# print(f"sum of odd is {s_odd} and sum of even is {s_even}")        

# reverse
    
# a=[10,20,30,40,50]
# for i in range(len(a)-1,-1,-1):    
#     print(a[i])

