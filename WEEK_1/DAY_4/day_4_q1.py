n = int(input("Enter the number of subjects: "))
marks = []

for i in range(n):
    v = float(input(f"Enter marks for subject {i + 1}: "))
    marks.append(v)

average = sum(marks) / len(marks)
highest = max(marks)
lowest = min(marks)

print("Marks:", marks)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
