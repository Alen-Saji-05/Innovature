# 📚 Student Record Management System

A lightweight CLI application to manage student records using **Python** and **MySQL**.

## ✨ Features

- **CRUD Operations** — Add, View, Update, and Delete student records
- **Search** — Find students by Name (partial match), Grade, or ID
- **Export** — Save all records to a CSV file
- **MySQL Storage** — Persistent data storage with auto table creation

## 🗂️ Project Structure

```
student_managment/
├── app.py              # Main CLI application
├── schema.sql          # Database schema (MySQL)
├── requirements.txt    # Python dependencies
├── students.csv        # Exported CSV (generated)
├── output.txt          # Sample run output
└── README.md
```

## 🛠️ Prerequisites

- **Python 3.x**
- **MySQL Server** (running locally)

## ⚙️ Setup & Installation

1. **Clone the repository**

   ```bash
   git clone <repo-url>
   cd student_managment
   ```

2. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up the database** (optional — the app auto-creates it on first run)

   ```bash
   mysql -u root -p < schema.sql
   ```

4. **Configure MySQL credentials** in `app.py` (line 7):
   ```python
   DB = mysql.connector.connect(host="localhost", user="root", password="your_password")
   ```

## 🚀 Usage

```bash
python app.py
```

### Menu Options

| Option | Action                       |
| ------ | ---------------------------- |
| 1      | Add a new student            |
| 2      | View all students            |
| 3      | Update a student field       |
| 4      | Delete a student by ID       |
| 5      | Search by name, grade, or ID |
| 6      | Export all records to CSV    |
| 7      | Exit                         |

### Sample Output

```
--- Student Record Management ---
1. Add Student
2. View All
3. Update Student
4. Delete Student
5. Search Student
6. Export to CSV
7. Exit
Choice: 2
ID   Name                Age  Grade     Email
-----------------------------------------------------------------
1    Alice Johnson       20   A         alice@example.com
2    Bob Smith           22   B         bob@example.com
```

## 📊 Database Schema

```sql
CREATE TABLE students (
    id    INT AUTO_INCREMENT PRIMARY KEY,
    name  VARCHAR(100),
    age   INT,
    grade VARCHAR(10),
    email VARCHAR(100)
);
```

## 📝 License

This project is for educational purposes.
