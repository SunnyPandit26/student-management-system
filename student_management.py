# Student Management System using List of Dictionaries

students = []

def add_student():
    print("\n--- Add New Student ---")
    s_id = input("Enter Student ID: ").strip()
    # Check duplicate ID
    for s in students:
        if s['id'].lower() == s_id.lower():
            print("Error: Student ID already exists!")
            return
    name = input("Enter Name: ").strip()
    age = input("Enter Age: ").strip()
    course = input("Enter Course: ").strip()
    marks = input("Enter Marks: ").strip()
    
    student = {
        "id": s_id,
        "name": name,
        "age": int(age) if age.isdigit() else age,
        "course": course,
        "marks": float(marks) if marks.replace('.', '', 1).isdigit() else marks
    }
    students.append(student)
    print("Student added successfully!")

def view_students():
    print("\n--- All Student Records ---")
    if not students:
        print("No student records found.")
        return
    print(f"{'ID':<10} {'Name':<20} {'Age':<5} {'Course':<15} {'Marks':<6}")
    print("-" * 60)
    for s in students:
        print(f"{s['id']:<10} {s['name']:<20} {s['age']:<5} {s['course']:<15} {s['marks']:<6}")

def search_student():
    print("\n--- Search Student ---")
    query = input("Enter Student ID or Name to search: ").strip().lower()
    found = [s for s in students if query == s['id'].lower() or query in s['name'].lower()]
    if found:
        print(f"\n{'ID':<10} {'Name':<20} {'Age':<5} {'Course':<15} {'Marks':<6}")
        print("-" * 60)
        for s in found:
            print(f"{s['id']:<10} {s['name']:<20} {s['age']:<5} {s['course']:<15} {s['marks']:<6}")
    else:
        print("No matching student record found.")

def update_student():
    print("\n--- Update Student Details ---")
    s_id = input("Enter Student ID to update: ").strip()
    for s in students:
        if s['id'].lower() == s_id.lower():
            print("Leave blank to keep existing value.")
            name = input(f"New Name ({s['name']}): ").strip()
            age = input(f"New Age ({s['age']}): ").strip()
            course = input(f"New Course ({s['course']}): ").strip()
            marks = input(f"New Marks ({s['marks']}): ").strip()
            
            if name: s['name'] = name
            if age: s['age'] = int(age) if age.isdigit() else age
            if course: s['course'] = course
            if marks: s['marks'] = float(marks) if marks.replace('.', '', 1).isdigit() else marks
            
            print("Student updated successfully!")
            return
    print("Student ID not found.")

def delete_student():
    print("\n--- Delete Student Record ---")
    s_id = input("Enter Student ID to delete: ").strip()
    for i, s in enumerate(students):
        if s['id'].lower() == s_id.lower():
            del students[i]
            print("Student record deleted successfully!")
            return
    print("Student ID not found.")

def main():
    while True:
        print("\n=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        
        choice = input("Enter choice (1-6): ").strip()
        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
