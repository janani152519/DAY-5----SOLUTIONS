students = {}
names = []
while True:
    print("\n1. Register Student")
    print("2. Search Student")
    print("3. Common Courses")
    print("4. All Courses")
    print("5. Remove Course")
    print("6. Display All")
    print("7. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        name = input("Enter student name: ").strip().title()
        if name not in students:
            students[name] = set()
            names.append(name)
        courses = input("Enter courses separated by comma: ").split(",")
        for course in courses:
            students[name].add(course.strip().title())
        print("Registration successful")
    elif ch == 2:
        name = input("Enter student name: ").strip().title()
        if name in students:
            print(name, ":", sorted(students[name]))
        else:
            print("Student not found")
    elif ch == 3:
        s1 = input("Enter first student: ").strip().title()
        s2 = input("Enter second student: ").strip().title()
        if s1 in students and s2 in students:
            print("Common courses:", sorted(students[s1] & students[s2]))
        else:
            print("Student not found")
    elif ch == 4:
        all_courses = set()
        for courses in students.values():
            all_courses.update(courses)
        print("All courses:", sorted(all_courses))
    elif ch == 5:
        name = input("Enter student name: ").strip().title()
        course = input("Enter course to remove: ").strip().title()
        if name in students and course in students[name]:
            students[name].remove(course)
            print("Updated details:", name, sorted(students[name]))
        else:
            print("Student or course not found")
    elif ch == 6:
        for name in names:
            print(name, ":", sorted(students[name]))
    elif ch == 7:
        break
    else:
        print("Invalid choice")
