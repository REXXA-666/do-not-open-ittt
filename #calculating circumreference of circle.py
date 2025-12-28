#calculating circumreference of circle 
r=float(input("enter radius:"))
#definition of func
def circle(r):
  return 2*3.14*r
print(circle(9))#here u pass the value of r u have to pass a number
def weather_condi():
  print("weather is pleasent in",spring)
  print("weather is same in",autumn)
spring="autumn"
autumn="winter"
weather_condi()
def add(p, q):
   return p+q
def subtract(p, q):
   return p - q
def multi(p,q):
   return p * q
def devision(p, q):
   return p / q
  #now we will take inputs from user
print("please select operation.")
print("a.add")
print("b.subtract")
print("c.multi")
print("d.division")
choice = input("please enter a choice a/b/c/d")
num_1 = int(input("please enter the first number"))
num_2 = int(input("please enter the second number"))
if choice == 'a':
  print(num_1, "+", num_2, "=", add(num_1, num_2))
elif choice == 'b':
  print(num_1, "-", num_2, "=", subtract(num_1, num_2))
elif choice == 'c':
  print(num_1, "*", num_2, "=", multi(num_1, num_2))
elif choice == 'd':
  print(num_1, "/", num_2, "=", devision(num_1, num_2))
else:
  print("invalid choice")