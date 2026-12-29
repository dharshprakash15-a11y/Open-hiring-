name = input("Enter student name: ")
mark = int(input("Enter your mark: "))

if mark >= 90:
    print("Grade A")
elif mark >= 75:
    print("Grade B")
elif mark >= 50:
    print("Grade C")
else:
    print("Grade F")

print("Student:", name)