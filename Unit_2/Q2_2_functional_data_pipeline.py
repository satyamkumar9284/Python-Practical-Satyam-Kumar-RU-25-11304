# Name: Satyam Kumar
# Roll Number: RU-25-11304
# Unit: 2 | Question: 2.2
# Recursive toolkit, scope examples, lambda, map and filter.

operations = 0  # Global operation counter

def factorial(n):
    global operations
    operations += 1
    return 1 if n <= 1 else n * factorial(n - 1)

def fibonacci(n):
    global operations
    operations += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def recursive_sum(values):
    global operations
    operations += 1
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

def show_profile(name, course):
    return f"{name} studies {course}."

def main():
    print(greet())
    print(greet(name="Satyam"))
    print(show_profile(course="Python", name="Satyam"))  # Keyword arguments
    nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
    print("Recursive sum:", recursive_sum(nums))
    print("Sorted values:", sorted(nums))
    target = int(input("Enter a value to search in sorted list: "))
    print("Binary search index:", binary_search(sorted(nums), target))
    n = int(input("Enter n for factorial and Fibonacci: "))
    if n < 0:
        print("n must be non-negative.")
        return
    print("Factorial:", factorial(n))
    print("Fibonacci sequence:", [fibonacci(i) for i in range(n)])
    clean = list(filter(lambda x: x >= 0, nums))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    transformed = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    print("Non-negative:", clean)
    print("Even values:", evens)
    print("After 10% discount:", transformed)
    print("Squared values:", squared)
    print("Total recursive operations:", operations)

if __name__ == "__main__":
    main()
