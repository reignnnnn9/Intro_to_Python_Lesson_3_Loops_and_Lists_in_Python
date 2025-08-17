#Empty list for user input
numbers = []
print("Enter 5 numbers")

for i in range(5): #i is just a variable
    while True:
        try:
            num = int(input(f"Number {i+1}:"))
            numbers.append(num)
            break
        except ValueError:
            print("Please enter a valid number")

print(f"Your numbers: {numbers}")

#Filter a list (Create new list with only certain items)
all_grades = [85,92,65,45,98,34,88]
pass_grades = []

for grade in all_grades:
    if grade >= 70:
        pass_grades.append(grade)
print(f"All grades: {all_grades}")
print(f"Passing grades: {pass_grades}")

#Converting
celsius_temps = [0,10,20,30,40]
fahrenheit_temps = []

for c in celsius_temps:
    f = (c*9/5) + 32
    fahrenheit_temps.append(f)
print(f"Celsius: {celsius_temps}")
print(f"Fahrenheit: {fahrenheit_temps}")

#Search for item in list
students = ["Alice","Bob","Henry","Robert"]
search_name = input("Enter a student name to search: ")
found = False
for student in students:
    if student.lower() == search_name.lower():
        found = True
        break
if found:
    print(f"Found: {search_name}")
else:
    print(f"{search_name} not found")

#Menu Validation
menu_options = ["add","remove","list","quit"]
print("Options:", menu_options)

while True:
    choice = input("Choose an option: ").lower()
    if choice in menu_options:
        print(f"You chose: {choice}")

        if choice == "quit":
            print("Goodbye")
            break
    else:
        print("Invalid option")