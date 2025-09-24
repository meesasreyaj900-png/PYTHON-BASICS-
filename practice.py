#find squares and cubes of a number
a=int(input("enter value of a="))
print(a**2)
b=int(input("enter value of b="))
print(b**3)

#convertions 
km=float(input("enter a value"))


#find the number whether it is odd or even
num=int(input("enter a value="))
if num%2==0:
    print("num is even")
else:
    print("num is odd")

#eligibility for voting
age=int(input("enter your age"))
if age >=18:
    print("you are eligible for voting")
else:
    print("you are'nt having proper age ")
      

# Input from user
year = int(input("Enter a year: "))

# Check leap year
if (year % 4 == 0):
    if (year % 100 == 0):
        if (year % 400 == 0):
            print(year, "is a leap year")
        else:
            print(year, "is not a leap year")
    else:
        print(year, "is a leap year")
else:
    print(year, "is not a leap year")

