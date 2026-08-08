# 🎓 Student Management System in Python

A concise, menu-driven **Student Management System** written in Python using a **list of dictionaries**.

---

## 🌟 Features

- ➕ **Add Student**: Add new student with ID, Name, Age, Course, and Marks.
- 📋 **View Students**: View all student records in a structured table.
- 🔍 **Search Student**: Search student by ID or Name.
- ✏️ **Update Student**: Update details of an existing student.
- 🗑️ **Delete Student**: Delete student record by ID.
- 🚪 **Exit**: Exit the program safely.

---

## 🏗️ Data Structure

Records are stored in a list of dictionaries (`students = []`):

```python
{
    "id": "101",
    "name": "Aarav Sharma",
    "age": 20,
    "course": "Computer Science",
    "marks": 92.5
}
```

---

## 🚀 How to Run

1. Make sure Python 3 is installed.
2. Open terminal/cmd in project directory and run:

```bash
python student_management.py
```

---

## 💻 Sample Terminal Output

```text
=== STUDENT MANAGEMENT SYSTEM ===
1. Add Student
2. View All Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit

--- All Student Records ---
ID         Name                 Age   Course          Marks 
------------------------------------------------------------
101        Aarav Sharma         20    Computer Sci    92.5  
102        Priya Verma          21    Information Tech 85.0  
```

---
