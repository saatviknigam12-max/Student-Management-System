# ==========================================
# WEEK 2 - FRIDAY
# PYTHON FILE HANDLING
# ==========================================

# 1. WRITE DATA TO A FILE

with open("example.txt", "w") as file:
    file.write("Hello Python!\n")
    file.write("I am learning File Handling.\n")
    file.write("This is Week 2 Friday practice.\n")

print("Data written successfully.")


# 2. READ DATA FROM A FILE

with open("example.txt", "r") as file:
    data = file.read()

print("\nFile Content:")
print(data)


# 3. READ FILE LINE BY LINE

with open("example.txt", "r") as file:
    print("Reading line by line:")

    for line in file:
        print(line.strip())


# 4. APPEND DATA TO A FILE

with open("example.txt", "a") as file:
    file.write("This line was added using append mode.\n")

print("\nNew data appended successfully.")


# 5. READ ALL LINES

with open("example.txt", "r") as file:
    lines = file.readlines()

print("\nAll Lines:")
print(lines)


# 6. CHECK IF FILE EXISTS

import os

if os.path.exists("example.txt"):
    print("\nexample.txt exists.")
else:
    print("\nexample.txt does not exist.")


# 7. FILE SIZE

if os.path.exists("example.txt"):
    size = os.path.getsize("example.txt")
    print("File size:", size, "bytes")


print("\nFile Handling Practice Completed!")
