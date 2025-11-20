import csv
assignments = []

print("--- Grade Generator ---")

while True:
    name = input("Enter Assignment Name: ")

    while True:
        category = input("Enter Category (FA/SA): ").upper()
        if category == "FA" or category == "SA":
            break
        print("Must be FA or SA")

    while True:
        grade = float(input("Enter Grade (0-100): "))
        if 0 <= grade <= 100:
            break
        print("Must be 0-100")

    while True:
        weight = float(input("Enter Weight: "))
        if weight > 0:
            break
        print("Must be positive")

    assignments.append({
        "name": name,
        "category": category,
        "grade": grade,
        "weight": weight
    })

    choice = input("Add another assignment? (y/n): ")
    if choice == "n":
        break
print("\nRESULTS")

fa_score = 0
sa_score = 0
fa_weight = 0
sa_weight = 0

for item in assignments:
    score = (item["grade"] / 100) * item["weight"]
    
    if item["category"] == "FA":
        fa_score += score
        fa_weight += item["weight"]
    else:
        sa_score += score
        sa_weight += item["weight"]

final_grade = fa_score + sa_score
gpa = (final_grade / 100) * 5

status = "PASS"
if fa_score < (fa_weight / 2):
    status = "FAIL"
if sa_score < (sa_weight / 2):
    status = "FAIL"

print("Total Formative:", fa_score, "/", fa_weight)
print("Total Summative:", sa_score, "/", sa_weight)
print("Total Grade:", final_grade)
print("GPA:", gpa)
print("Status:", status)
with open("grades.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Assignment", "Category", "Grade", "Weight"])
    for item in assignments:
        writer.writerow([item["name"], item["category"], item["grade"], item["weight"]])