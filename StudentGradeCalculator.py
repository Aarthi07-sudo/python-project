def calculate_average(m1, m2, m3):
    return (m1 + m2 + m3) / 3

def calculate_grade(avg):
    if avg >= 90:
        return "A Grade"
    elif avg >= 80:
        return "B Grade"
    elif avg >= 70:
        return "C Grade"
    elif avg >= 60:
        return "D Grade"
    elif avg >= 50:
        return "E Grade"
    else:
        return "Fail"

m1 = float(input("Enter mark 1: "))
m2 = float(input("Enter mark 2: "))
m3 = float(input("Enter mark 3: "))

average = calculate_average(m1, m2, m3)
grade = calculate_grade(average)

print("Average:", average)
print("Grade:", grade)