# char = input("please provide your character")

# if char in "aeiouAEIOU" :
#     print("vowel")
# else:
#     print("consonant")


# if "hel" in "hello":
#     print ("true")

#  range (start, stop, step)
# we can use for loops for multiple purposes

# for i in range (10,51,1):
#     print(i)
 
# for i in range (101):
    # print("hello world")


# for c in range (200,351):
#    print(c)


# for i in range(-1,-51,-1):
#    print(i)
# for i in range(50,-51,-1):
#    print(i)

# a= int(input("what table you want --"))
# for i in range(a,(a*10)+1,a):
#    print(i)


k="SAJRUG"
j=""
for i in range(len(k)-1,-1,-1):
    j=j+k[i]
print(j)
