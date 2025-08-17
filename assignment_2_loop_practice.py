# 1. Counting
print("Counting up: ")
counter = 1
while counter <= 10:
    print(counter)
    counter += 1

print("Counting down: ")
counter = 10
while counter >= 1:
    print(counter)
    counter -= 1
# Ask the user for a number and count up to that number
num = int(input("Enter a number to count to: "))
print(f"Counting to {num}")

# 2. Input validation

# 3. Grade average
grades = [85, 92, 78, 95, 88]

total = 0
count = 0

for grade in grades:
    print(f"Grade {count + 1}: {grade}")
    total += grade
    count += 1

average = total / count
print(f"Average grade: {average:.1f}") #.1f gives number to 1 decimal point
