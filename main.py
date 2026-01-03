#identity operator
a=1.2
if(type(a) is float):
   print("it is true")
else:
   print("it is NOT true")

y=10
x=10
if(y is x):
   print("they are identical")
x=90
if(y is not x):
   print("they have DIFFRENT identity")

#membership operators
if "a" in "sdwaqkjsfd":
   print("it is part of it")
if "a" not in "sdwaqkjsfd":
   print("it is in sdwaqkjsfd")
#bitwise
a=4
b=2
#2-0010 4-0100
print("and",(a&b))
print("or",(a|b))