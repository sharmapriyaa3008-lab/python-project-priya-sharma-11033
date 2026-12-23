# Name: Priya Sharma
# Roll Number: 11033
# Unit: 2
# Question Number: 2.2

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return f"Hello, {name}!"

def show_details(name, course):
    return f"{name} is studying {course}."

def track_operation():
    global operations
    operations += 1

while True:
    print("\n1. Fibonacci  2. Factorial  3. Recursive list sum")
    print("4. Binary search  5. Scope/default/keyword demo")
    print("6. Data pipeline  0. Exit")
    choice = input("Choose: ")

    if choice == "0":
        break
    elif choice == "1":
        n = int(input("Enter n (0-20): "))
        if 0 <= n <= 20:
            print("Fibonacci:", [fibonacci(i) for i in range(n)])
            track_operation()
        else:
            print("Enter a value from 0 to 20.")
    elif choice == "2":
        n = int(input("Enter a non-negative integer (0-20): "))
        if 0 <= n <= 20:
            print("Factorial:", factorial(n))
            track_operation()
        else:
            print("Invalid input.")
    elif choice == "3":
        values = list(map(int, input("Enter integers separated by spaces: ").split()))
        print("Recursive sum:", recursive_sum(values))
        track_operation()
    elif choice == "4":
        values = sorted(map(int, input("Enter integers: ").split()))
        target = int(input("Target: "))
        print("Sorted list:", values)
        print("Index:", binary_search(values, target))
        track_operation()
    elif choice == "5":
        print(greet())
        print(greet(input("Name: ")))
        print(show_details(course="B.Tech CSE", name="Priya"))
        print("Local variable example: function parameters exist inside their function.")
        print("Global operation count:", operations)
        track_operation()
    elif choice == "6":
        values = list(map(float, input("Enter numbers separated by spaces: ").split()))
        clean = list(filter(lambda x: x >= 0, values))
        evens = list(filter(lambda x: x % 2 == 0, map(int, clean)))
        discounted = list(map(lambda x: round(x * 0.90, 2), clean))
        squared = list(map(lambda x: round(x ** 2, 2), clean))
        print("After removing negatives:", clean)
        print("Even values:", evens)
        print("10% discounted values:", discounted)
        print("Squared values:", squared)
        track_operation()
    else:
        print("Invalid choice.")

print("Total operations executed:", operations)
