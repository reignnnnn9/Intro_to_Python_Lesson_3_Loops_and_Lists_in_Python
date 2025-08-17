movies = ["Movie1","Movie2","Movie3","Movie4","Movie5"]
numbers = [9,99,999,9999,99999]
empty = []

print(f"My favorite movies: {movies}")
print(f"First Movie: {movies[0]}")
print(f"Last Movie: {movies[4]}")
print("\n")

print(f"Numbers before: {numbers}")
numbers[2] = 7
print(f"Numbers after changing third: {numbers}")
print("\n")

print(f"Total movies: {len(movies)}")
movies.append("Movie6")
movies.append("Movie7")
print(f"After adding movies: {movies}")
last_item = movies.pop()
print(f"Removed: {last_item}")
print(f"After removing: {movies}")
print("\n")


#checking for a number
# value_to_check = 45

# if value_to_check in numbers:
#     print(f"Found {value_to_check} in the list")
# else:
#     print(f"Did not find {value_to_check}")