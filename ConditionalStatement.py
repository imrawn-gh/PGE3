x = 0
y = 5
if (x < y):
    print ("The value of x is less than y.")
if y < x:
    print("The value of y is less than x.")
if y > 3 and x < 3:
    print("Yes, both conditions are True!")
if x > y or y > 3:
    print("Yes, one of the conditions is True!")

feelings = ['Happy', 'Excited']
if 'Happy' in feelings:
    print("Yes, Happy is inside the feelings List!")

if 'Sad' not in feelings:
    print("Yes, Sad is not inside the feelings List!")

x = 80
if x > 100:
    print("x has a value of more than 100")
else:
    print("x has a value of less than 100")

user_input = input("Are you tired? ")
if user_input.lower() == "yes":
    print("You can take a power nap!")
else:
    print("Great! Let's continue!")

name = input("Please enter your name: ")
if name == "Daniel":
    print("Hello Daniel!")
elif name == "Joe":
    print("Hello Joe!")
elif name == "Mary":
    print("Hello Mary!")
else:
    print("I don't know who you are!")


first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))

if first_number > second_number:
    print("The first number is bigger than the second number.")
elif second_number > first_number:
    print("The second number is bigger than the first number.")
else:
    print("The two numbers are equal.")


mark = float(input("Please enter your mark: "))

if mark > 100:
    print("Invalid Entry")
elif mark >= 80:
    print("Your grade is A")
elif mark >= 70:
    print("Your grade is B")
elif mark >= 60:
    print("Your grade is C")
elif mark >= 50:
    print("Your grade is D")
else:
    print("Your grade is F")












