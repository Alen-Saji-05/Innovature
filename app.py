# Student Record Management CLI App
# Uses MySQL for storage with CRUD, search, and CSV export

import mysql.connector, csv

# --- Database Setup ---
DB = mysql.connector.connect(host="localhost", user="root", password="12345678")
cur = DB.cursor()
cur.execute("CREATE DATABASE IF NOT EXISTS student_management")
cur.execute("USE student_management")
cur.execute("""CREATE TABLE IF NOT EXISTS students(
    id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(100),
    age INT, grade VARCHAR(10), email VARCHAR(100))""")
DB.commit()

# --- CRUD Operations ---

def add():
    """Add a new student record to the database."""
    n, a, g, e = input("Name: "), int(input("Age: ")), input("Grade: "), input("Email: ")
    cur.execute("INSERT INTO students(name,age,grade,email) VALUES(%s,%s,%s,%s)", (n, a, g, e))
    DB.commit(); print("Student added.")

def view():
    """Display all student records in a formatted table."""
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    if not rows: print("No records."); return
    print(f"{'ID':<5}{'Name':<20}{'Age':<5}{'Grade':<10}{'Email':<25}")
    print("-" * 65)
    for r in rows: print(f"{r[0]:<5}{r[1]:<20}{r[2]:<5}{r[3]:<10}{r[4]:<25}")

def update():
    """Update a specific field of a student record by ID."""
    sid = int(input("Student ID to update: "))
    field = input("Field (name/age/grade/email): ").strip().lower()
    if field not in ("name", "age", "grade", "email"): print("Invalid field."); return
    val = input(f"New {field}: ")
    cur.execute(f"UPDATE students SET {field}=%s WHERE id=%s", (val, sid))
    DB.commit(); print("Updated." if cur.rowcount else "ID not found.")

def delete():
    """Delete a student record by ID."""
    sid = int(input("Student ID to delete: "))
    cur.execute("DELETE FROM students WHERE id=%s", (sid,))
    DB.commit(); print("Deleted." if cur.rowcount else "ID not found.")

# --- Search ---

def search():
    """Search students by name (partial match), grade, or ID."""
    by = input("Search by (name/grade/id): ").strip().lower()
    if by not in ("name", "grade", "id"): print("Invalid option."); return
    val = input(f"Enter {by}: ")
    # Use LIKE for name/grade (partial match), exact match for ID
    q = f"SELECT * FROM students WHERE {by}=%s" if by == "id" else f"SELECT * FROM students WHERE {by} LIKE %s"
    cur.execute(q, (val,) if by == "id" else (f"%{val}%",))
    rows = cur.fetchall()
    if not rows: print("No results."); return
    print(f"{'ID':<5}{'Name':<20}{'Age':<5}{'Grade':<10}{'Email':<25}")
    print("-" * 65)
    for r in rows: print(f"{r[0]:<5}{r[1]:<20}{r[2]:<5}{r[3]:<10}{r[4]:<25}")

# --- Export ---

def export_csv():
    """Export all student records to students.csv."""
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    if not rows: print("No data to export."); return
    with open("students.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Age", "Grade", "Email"])
        w.writerows(rows)
    print("Exported to students.csv")

# --- Main Menu Loop ---

menu = {"1": ("Add Student", add), "2": ("View All", view), "3": ("Update Student", update),
        "4": ("Delete Student", delete), "5": ("Search Student", search), "6": ("Export to CSV", export_csv)}

while True:
    print("\n--- Student Record Management ---")
    for k, (label, _) in menu.items(): print(f"{k}. {label}")
    print("7. Exit")
    ch = input("Choice: ").strip()
    if ch == "7": print("Bye!"); break
    if ch in menu: menu[ch][1]()
    else: print("Invalid choice.")
