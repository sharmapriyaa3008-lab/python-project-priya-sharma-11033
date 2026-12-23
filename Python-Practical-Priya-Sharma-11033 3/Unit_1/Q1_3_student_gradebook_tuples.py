# Name: Priya Sharma
# Roll Number: 11033
# Unit: 1
# Question Number: 1.3

students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): "))
                  for j in range(4))
    students.append((roll, name, marks))

def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"

results = []
subject_totals = [0.0] * 4
passed_all = 0

print("\n--- STUDENT RESULT ---")
for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    letter = grade(percentage)
    results.append((name, percentage, letter))
    for j, mark in enumerate(marks):
        subject_totals[j] += mark
    if all(mark >= 40 for mark in marks):
        passed_all += 1
    print(f"{roll:<10} {name:<15} Total: {total:6.1f} "
          f"Percentage: {percentage:5.2f}% Grade: {letter}")

if students:
    topper = max(results, key=lambda x: x[1])
    lowest = min(results, key=lambda x: x[1])
    print("\nTopper:", topper)
    print("Lowest scorer:", lowest)
    print("Subject-wise averages:",
          tuple(round(total / n, 2) for total in subject_totals))
    print("Students passing all subjects:", passed_all)
    ranked = tuple(sorted(results, key=lambda x: x[1], reverse=True))
    print("Ranked students (name, percentage, grade):", ranked)
else:
    print("No student records entered.")
