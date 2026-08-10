# ==========================================
# WEEK 2 - FRIDAY
# 3 MIXED PYTHON PROBLEMS
# ==========================================


# ==========================================
# PROBLEM 1: STUDENT GRADE SYSTEM
# ==========================================

print("====================================")
print("PROBLEM 1 - STUDENT GRADE SYSTEM")
print("====================================")

marks = []

for i in range(1, 6):
    mark = float(input(f"Enter marks for subject {i}: "))
    marks.append(mark)

total = sum(marks)
average = total / len(marks)

if average >= 90:
    grade = "A"
elif average >= 75:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 40:
    grade = "D"
else:
    grade = "F"

print("\nStudent Result")
print("----------------------")
print("Marks:", marks)
print("Total:", total)
print("Average:", average)
print("Grade:", grade)


# ==========================================
# PROBLEM 2: WORD & CHARACTER ANALYZER
# ==========================================

print("\n====================================")
print("PROBLEM 2 - WORD & CHARACTER ANALYZER")
print("====================================")

sentence = input("Enter a sentence: ")

# Number of words
words = sentence.split()
total_words = len(words)

# Number of characters
total_characters = len(sentence)

# Count vowels and consonants
vowels = 0
consonants = 0

for ch in sentence.lower():

    if ch.isalpha():

        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("\nSentence Analysis")
print("----------------------")
print("Total words:", total_words)
print("Total characters:", total_characters)
print("Number of vowels:", vowels)
print("Number of consonants:", consonants)


# ==========================================
# PROBLEM 3: NUMBER TOOLKIT
# ==========================================

print("\n====================================")
print("PROBLEM 3 - NUMBER TOOLKIT")
print("====================================")


# Function to check prime
def is_prime(number):

    if number < 2:
        return False

    for i in range(2, int(number ** 0.5) + 1):

        if number % i == 0:
            return False

    return True


# Function to calculate factorial
def factorial(number):

    result = 1

    for i in range(1, number + 1):
        result *= i

    return result


# Function to check palindrome
def is_palindrome(number):

    text = str(number)

    return text == text[::-1]


while True:

    print("\n---------- NUMBER TOOLKIT ----------")
    print("1. Check if number is Prime")
    print("2. Find Factorial")
    print("3. Check Palindrome")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        number = int(input("Enter a number: "))

        if is_prime(number):
            print(number, "is a Prime number.")
        else:
            print(number, "is not a Prime number.")

    elif choice == "2":

        number = int(input("Enter a number: "))

        if number < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            print("Factorial:", factorial(number))

    elif choice == "3":

        number = int(input("Enter a number: "))

        if is_palindrome(number):
            print(number, "is a Palindrome.")
        else:
            print(number, "is not a Palindrome.")

    elif choice == "4":

        print("Exiting Number Toolkit...")
        break

    else:

        print("Invalid choice. Please try again.")


print("\n====================================")
print("ALL 3 MIXED PROBLEMS COMPLETED!")
print("====================================")