#Empty list
shopping_cart = []
print("Empty cart: ", shopping_cart)

#List with items
fruits = ["apple","banana","orange","strawberry"]
print("Fruits: ", fruits)

#Number list
grades = [89,95,23,100,59,299992]
print("Grades: ", grades)

#Mixed data types - not recommended
mixed = ["Alice",25,True,3.14] 
print("Mixed: ", mixed)

list_of_lists = [fruits,grades,mixed]
print("List of lists: ", list_of_lists)

#Index numbers
#           0       1       2       3       4
colors = ["red","green","blue","purple","yellow"]

#Positive Indexing - from the beginning
print(f"First Color: {colors[0]}")
print(f"Second Color: {colors[1]}")

#Negative Indexing - from the end
print(f"Last Color: {colors[-1]}")
print(f"2nd to Last Color: {colors[-2]}")

#Length of list
print(f"Number of colors: {len(colors)}")

print(f"Last color (Using Len()): {colors[len(colors) - 1]}") #looks for index number

#Common error/mistake
try:
    print(colors[5]) #in this list there is no 5th index number
except IndexError as e:
    print("Error", e)

# == Modifying lists (lists are mutable) ==
#Original list
numbers = [1,2,3]
print(f"Original numbers: {numbers}")

#Change an existing element
numbers[1] = 20
print(f"After change: {numbers}")

#Add to the end of the list
numbers.append(4)
print(f"After append: {numbers}")

#Insert at a specific position - shifts exisiting items to right of where
numbers.insert(0, 10) #(where, what)
print(f"After insert: {numbers}")

#Remove last item
last_item = numbers.pop()
print(f"Removed: {last_item}")
print(f"After pop: {numbers}")

#Remove specific item
numbers.remove(20) #removes whats in () from list
print(f"After remove: {numbers}")