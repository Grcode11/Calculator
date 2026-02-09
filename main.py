# Calculator
#Basic Calculator

print("HI Welcome try out this calculator")

One = input("Enter a number")
One = float(One)

Two = input("Enter another number")
Two = float(Two)

Ask = input("Would you like to add, subtract, divide, or multiply?").lower()

if Ask == "multiply":
  Anser =  One * Two 
  print(Anser)

if Ask == "subtract":
  Anser =  One - Two 
  print(Anser)
  
if Ask == "add":
  Anser =  One + Two 
  print(Anser)
  
if Ask == "divide":
  Anser =  One / Two 
  print(Anser)
  



