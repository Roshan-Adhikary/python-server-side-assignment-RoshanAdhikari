# 2. Create a program that takes a list of student names and stores them in a file. Then, read
# the file and display the contents.


names = input("Enter student names separated by commas: ")

with open("students.txt", "w") as file:
    file.write(names)


with open("students.txt", "r") as file:
    content = file.read()

    print("\n\nStudent names::")
    for name in content.split(","):
        print(name.strip())