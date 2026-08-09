# WEEK 2 - THURSDAY
# DSA - 3 STRING PROBLEMS


# Q1. Check if a String is Palindrome
def is_palindrome(s):
    s = ''.join(ch.lower() for ch in s if ch.isalnum())
    return s == s[::-1]


# Q2. Count Words in a String
def count_words(s):
    s = s.strip()

    if s == "":
        return 0

    return len(s.split())


# Q3. Find First Non-Repeating Character
def first_non_repeating(s):
    frequency = {}

    # Count frequency of each character
    for ch in s:
        frequency[ch] = frequency.get(ch, 0) + 1

    # Find first character with frequency 1
    for ch in s:
        if frequency[ch] == 1:
            return ch

    return None


# -----------------------------
# TEST PROGRAMS
# -----------------------------

# Q1
s1 = "A man a plan a canal Panama"
print("Q1 - Palindrome:")
print(is_palindrome(s1))


# Q2
s2 = "Hello world, welcome to Python"
print("\nQ2 - Word Count:")
print(count_words(s2))


# Q3
s3 = "swiss"
print("\nQ3 - First Non-Repeating Character:")
print(first_non_repeating(s3))