total = 0

for i in range(1, 6):
    mark = int(input("Enter subject mark: "))
    total = total + mark

average = total / 5

print("Total marks:", total)
print("Average:", average)