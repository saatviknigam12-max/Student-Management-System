# ==========================================
# WEEK 3 - MONDAY
# CLASSES & OBJECTS + 3 ARRAY PROBLEMS
# ==========================================


# ==========================================
# PART 1: CLASSES & OBJECTS
# ==========================================

print("====================================")
print("PART 1 - CLASSES & OBJECTS")
print("====================================")


class Student:

    # Constructor
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    # Method
    def display(self):
        print("Name   :", self.name)
        print("Age    :", self.age)
        print("Marks  :", self.marks)


# Creating an object
student1 = Student("Saatvik", 20, 85)

# Calling method
student1.display()


# ==========================================
# PART 2: ARRAY PROBLEM 1
# FIND MAXIMUM ELEMENT
# ==========================================

print("\n====================================")
print("PROBLEM 1 - MAXIMUM ELEMENT")
print("====================================")


arr1 = [3, 1, 7, 2, 9]

max_value = arr1[0]

for num in arr1:

    if num > max_value:
        max_value = num


print("Array:", arr1)
print("Maximum element:", max_value)


# ==========================================
# PART 3: ARRAY PROBLEM 2
# FIND SECOND LARGEST ELEMENT
# ==========================================

print("\n====================================")
print("PROBLEM 2 - SECOND LARGEST ELEMENT")
print("====================================")


arr2 = [10, 5, 20, 8, 20]

# Remove duplicate values
unique_arr = list(set(arr2))

if len(unique_arr) < 2:

    print("Second largest element does not exist.")

else:

    unique_arr.sort()

    second_largest = unique_arr[-2]

    print("Array:", arr2)
    print("Second largest element:", second_largest)


# ==========================================
# PART 4: ARRAY PROBLEM 3
# CHECK IF ARRAY IS SORTED
# ==========================================

print("\n====================================")
print("PROBLEM 3 - CHECK SORTED ARRAY")
print("====================================")


arr3 = [1, 2, 3, 4, 5]

is_sorted = True

for i in range(len(arr3) - 1):

    if arr3[i] > arr3[i + 1]:

        is_sorted = False
        break


print("Array:", arr3)
print("Is array sorted?", is_sorted)


# ==========================================
# END
# ==========================================

print("\n====================================")
print("MONDAY TASK COMPLETED!")
print("====================================")