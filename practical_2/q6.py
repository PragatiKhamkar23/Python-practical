def execution_time(func):
    def wrapper(n):
        print("Function Started")
        func(n)
        print("Function Finished")
    return wrapper


@execution_time
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i

    print("Factorial =", fact)


num = int(input("Enter a number: "))
factorial(num)