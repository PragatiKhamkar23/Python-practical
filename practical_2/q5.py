from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 1. Generate squares using map()
squares = list(map(lambda x: x * x, numbers))

# 2. Extract even numbers using filter()
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

# 3. Calculate sum using reduce()
total = reduce(lambda x, y: x + y, numbers)

# Display results
print("Squares:", squares)
print("Even Numbers:", even_numbers)
print("Sum of Numbers:", total)