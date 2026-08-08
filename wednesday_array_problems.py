# ==========================================
# WEEK 2 - WEDNESDAY
# DSA - ARRAY PROBLEMS
# ==========================================


# Q1. Find Maximum Element
def find_max(arr):

    max_value = arr[0]

    for num in arr:
        if num > max_value:
            max_value = num

    return max_value


# Q2. Find Second Largest Element
def second_largest(arr):

    if len(arr) < 2:
        return None

    largest = float("-inf")
    second = float("-inf")

    for num in arr:

        if num > largest:
            second = largest
            largest = num

        elif num > second and num != largest:
            second = num

    if second == float("-inf"):
        return None

    return second


# Q3. Check if Array is Sorted
def is_sorted(arr):

    for i in range(len(arr) - 1):

        if arr[i] > arr[i + 1]:
            return False

    return True


# ==========================================
# TESTING
# ==========================================

arr1 = [3, 7, 2, 9, 5]
print("Array 1:", arr1)
print("Maximum:", find_max(arr1))


arr2 = [10, 20, 4, 45, 99, 1]
print("\nArray 2:", arr2)
print("Second Largest:", second_largest(arr2))


arr3 = [1, 2, 3, 5, 7]
print("\nArray 3:", arr3)
print("Is Sorted:", is_sorted(arr3))
