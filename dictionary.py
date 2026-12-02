grades = {
    "Alice": "A",
    "Bob": "B"
}

print("1. Add a new student")
print("2. Update an existing student's grade")
print("3. Print all student grades")

choice = input("Choose an option (1, 2, or 3): ")

if choice == "1":
    name = input("Enter student name: ")
    if name in grades:
        print( name + " already exists. Use option 2 to update their grade.")
    else:
        grade = input("Enter grade: ")
        grades[name] = grade
        print("Added " + name + " with grade " + grade)

elif choice == "2":
    name = input("Enter student name to update: ")
    if name in grades:
        grade = input("Enter new grade: ")
        grades[name] = grade
        print("Updated " + name + "'s grade to " + grade)
    else:
        print( name + " not found in the records.")

elif choice == "3":
    print("\n--- All Student Grades ---")
    for name, grade in grades.items():
        print({name : grade})

else:
    print("Invalid option selected.")
