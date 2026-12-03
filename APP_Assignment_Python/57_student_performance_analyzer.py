def analyze(students):
    if not students: return None
    marks = [student["marks"] for student in students]
    top = max(students, key=lambda student: student["marks"])
    average = sum(marks)/len(marks)
    return {"average": average, "highest": top, "passed": sum(mark >= 40 for mark in marks)}

if __name__ == "__main__":
    count = int(input("Number of students: "))
    students = []
    for _ in range(count):
        name = input("Name: ")
        marks = float(input("Marks: "))
        students.append({"name": name, "marks": marks})
    result = analyze(students)
    if result:
        print(f"Class average: {result['average']:.2f}")
        print("Highest scorer:", result["highest"]["name"], result["highest"]["marks"])
        print("Students passed:", result["passed"])
