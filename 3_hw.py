#1  SI
p=8000
r=5
t=3
si=(p*r*t)/100
print("your simple interest is", si)


#2  CI
p=5000
r=10
t=2
a= (p*(1+(r/100))**t)
ci= a-p
print(" your compound interest is", ci)


#3 profit

cp=150
sp=200
profit= sp-cp
print("your profit is rs" , profit )

#4 loss
cp=900
sp=750
loss=cp-sp
print("your loss is rs", loss)


#5 profit %
cp=120
sp=150
profit= sp - cp
profit %= (profit/cp)*100
print("your profit percent is", profit )


#6 discount calculation
mp=1000
sp=850
discount= mp - sp
print("your discount is rs", discount)


#7 percent increase

newvalue = int(input("Enter the new value: "))
oldvalue = int(input("Enter the old value: ")) 
percent_increase = ((newvalue - oldvalue)/ oldvalue)*100
print ("The percent increase is", percent_increase, "%")

#8 average

a=475
b=489
c=294
d=970
e=567
average = ( a+b+c+d+e)/(5)
print("The average is", average)

# 9 speed, distance, time

distance = int(input("enter the distance in km: "))
time= float(input("enter the time in hours: "))
speed = distance / time
print("The speed is", speed, "km/h")

time = distance / speed
print("The time taken is", time, "hours")

# 10 area of a rectangle

length= int(input('enter the length'))
breadth= int(input("enter the breadth"))
area = length*breadth
print("The area of the rectangle is", area ,'m')

length= 15
breadth= 8
area = length * breadth
print("The area of the rectangle is", area ,'cm')



