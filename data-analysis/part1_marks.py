marks = [45, 67, 89, 90, 76, 55, 20]
total_marks = sum(marks)
average_marks = total_marks / len(marks)
highest_marks = max(marks)
lowest_marks = min(marks)
print("Total Marks:", total_marks)
print("Average Marks:", average_marks)
print("Highest Marks:", highest_marks)
print("Lowest Marks:", lowest_marks)


def grade(mark):
    if mark >= 40:
        return "pass"
    else:
        return "fail"


passed = 0
print("\nStudent Results:")
for mark in marks:
    result = grade(mark)
    print(f"Mark:{mark}, Result:{result}")

    if result == "pass":
        passed += 1
print("\Total Students:", len(marks))
print("passed Students:", passed)
print("failed Students:", len(marks) - passed)
