def analyze_numbers(numbers):
    print("Maximum value:", max(numbers))
    print("Minimum value:", min(numbers))
    print("Sum of all values:", sum(numbers))
    print("Average value:", sum(numbers) / len(numbers))

# Accept numbers from user
numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

# Function call
analyze_numbers(numbers)