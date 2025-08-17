#While Loops
print("Counting from 1-5: ")
counter = 1 #starts at
while counter <= 5: #condition-counts up to 
    print(counter)
    counter = counter + 1 #same as counter += 1 (shorthand)(adds 1 to counter every loop, can change number)
print("Done counting")

#Can also use
is_continue = True

while is_continue:
    if counter == 100:
        is_continue = False #makes loop stop at 100

    print("Counting...")
    counter += 1

#Countdown
countdown = 5
while countdown >= 1:
    print(f"T-Minus {countdown}")
    countdown = countdown - 1 # or use countdown -= 1 (shorthand)
print("Blast off!")

#For Loops
print("Counting from 1 to 5:")
for num in range(1, 6): #6 is excluded so will count to 5 - defaulted to count by ones
    print(num) #num is just a variable - use whatever

for num in range(0, 21, 5): #extra comma tells code to count by 5s - format: range(start, stop, step)
    print(num)

fruits = ["apple", "banana", "cherry"] #[] used for lists
for fruit in fruits:
    print(fruit) #here fruit is the variable - this prints individual items in list

word = "hello" 
for letter in word:
    print(letter) 

for x in range(0, 10):
    if x == 6:
        break #when code reaches x == 6 it will break/stops
    print(x)

grade_list = [] #add numbers w commas