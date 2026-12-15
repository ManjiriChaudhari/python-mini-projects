def marks_analyzer(marks):
    if not isinstance(marks, list):
        return "Argument must be a list."

    if len(marks) == 0:
        return "The list cannot be empty."

    for mark in marks:
        if not isinstance(mark, (int, float)):
            return "All marks must be numbers."

        if mark < 0 or mark > 100:
            return "Marks should be between 0 and 100."

    highest = max(marks)
    lowest = min(marks)
    average = sum(marks) / len(marks)

    passed = []
    failed = []

    for mark in marks:
        if mark >= 40:
            passed.append(mark)
        else:
            failed.append(mark)

    return {
        "Marks": marks,
        "Highest": highest,
        "Lowest": lowest,
        "Average": round(average, 2),
        "Passed Students": len(passed),
        "Failed Students": len(failed)
    }


student_marks = [78, 45, 92, 33, 67, 89, 55]

result = marks_analyzer(student_marks)

print(result)
