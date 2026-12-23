# Name:Vicky Sao
# Roll No: RU-25-10713
# Unit: 2
# Question: 2.2

operations = 0

# Recursive Factorial
def factorial(n):
    global operations
    operations += 1

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Recursive Fibonacci
def fibonacci(n):
    global operations
    operations += 1

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive List Sum
def list_sum(lst):
    global operations
    operations += 1

    if len(lst) == 0:
        return 0

    return lst[0] + list_sum(lst[1:])


# Recursive Binary Search
def binary_search(arr, low, high, key):
    global operations
    operations += 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binary_search(arr, low, mid - 1, key)

    else:
        return binary_search(arr, mid + 1, high, key)


# Default Arguments
def greet(name="Student"):
    print("Hello", name)


# Keyword Arguments and Local Scope
def add(a, b):
    result = a + b
    print("Addition:", result)


# Main Menu
while True:

    print("\n===== FUNCTIONAL TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Data Transformation Pipeline")
    print("7. Total Operations")
    print("8. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == 2:
        n = int(input("Enter number of terms: "))

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()

    elif choice == 3:
        lst = list(map(int, input("Enter numbers: ").split()))
        print("List Sum:", list_sum(lst))

    elif choice == 4:
        arr = list(map(int, input("Enter sorted numbers: ").split()))
        key = int(input("Enter search element: "))

        result = binary_search(arr, 0, len(arr) - 1, key)

        if result != -1:
            print("Element found at index:", result)
        else:
            print("Element not found")

    elif choice == 5:
        greet()
        greet("Bittu")

        add(b=20, a=10)

    elif choice == 6:
        nums = list(map(int, input("Enter numbers: ").split()))

        # Remove negative numbers
        clean = list(filter(lambda x: x >= 0, nums))

        # Extract even numbers
        even = list(filter(lambda x: x % 2 == 0, clean))

        # Square each number
        squared = list(map(lambda x: x ** 2, even))

        # Apply 10% discount
        discounted = list(map(lambda x: x * 0.9, squared))

        print("Clean Numbers:", clean)
        print("Even Numbers:", even)
        print("Squared Numbers:", squared)
        print("Discounted Values:", discounted)

    elif choice == 7:
        print("Total Operations Executed:", operations)

    elif choice == 8:
        print("Program Exited")
        break

    else:
        print("Invalid Choice!")
        continue