# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 2 | Question: 2.1


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def binary_search(arr, target, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] > target:
        return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)


if __name__ == "__main__":
    data = [4, 9, 15, 23, 42, 56, 78]
    print("Factorial(5):", factorial(5))
    print("Fibonacci(7):", fibonacci(7))
    print("Recursive sum:", recursive_sum(data))
    print("Binary search (42):", binary_search(data, 42))
    print("Binary search (99):", binary_search(data, 99))