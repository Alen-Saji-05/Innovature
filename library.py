import csv, os
from datetime import datetime, timedelta

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
os.makedirs(DATA_DIR, exist_ok=True)
BOOKS_CSV = os.path.join(DATA_DIR, "books.csv")
MEMBERS_CSV = os.path.join(DATA_DIR, "members.csv")
TRANSACTIONS_CSV = os.path.join(DATA_DIR, "transactions.csv")
LATE_FEE_PER_DAY = 2.0  # Rs per day
BORROW_DAYS = 14


# ── Models ──────────────────────────────────────────────
class Book:
    fields = ["id", "title", "author", "available"]
    def __init__(self, id, title, author, available="yes"):
        self.id, self.title, self.author = id, title, author
        self.available = available
    def row(self): return [self.id, self.title, self.author, self.available]

class Member:
    fields = ["id", "name"]
    def __init__(self, id, name):
        self.id, self.name = id, name
    def row(self): return [self.id, self.name]

class Transaction:
    fields = ["id", "book_id", "member_id", "borrow_date", "due_date", "return_date", "late_fee"]
    def __init__(self, id, book_id, member_id, borrow_date, due_date, return_date="", late_fee="0"):
        self.id, self.book_id, self.member_id = id, book_id, member_id
        self.borrow_date, self.due_date = borrow_date, due_date
        self.return_date, self.late_fee = return_date, late_fee
    def row(self): return [self.id, self.book_id, self.member_id,
                           self.borrow_date, self.due_date, self.return_date, self.late_fee]


# ── CSV helpers ─────────────────────────────────────────
def read_csv(path, cls):
    if not os.path.exists(path): return []
    try:
        with open(path, newline="") as f:
            reader = csv.reader(f)
            next(reader, None)  # skip header
            return [cls(*row) for row in reader]
    except Exception as e:
        print(f"Error reading {path}: {e}"); return []

def write_csv(path, fields, items):
    try:
        with open(path, "w", newline="") as f:
            w = csv.writer(f); w.writerow(fields)
            for item in items: w.writerow(item.row())
    except Exception as e:
        print(f"Error writing {path}: {e}")

def next_id(items):
    return str(max((int(i.id) for i in items), default=0) + 1)


# ── Seed sample data if CSVs don't exist ────────────────
def seed():
    if not os.path.exists(BOOKS_CSV):
        books = [Book("1","The Great Gatsby","F. Scott Fitzgerald"),
                 Book("2","1984","George Orwell"),
                 Book("3","To Kill a Mockingbird","Harper Lee")]
        write_csv(BOOKS_CSV, Book.fields, books)
    if not os.path.exists(MEMBERS_CSV):
        members = [Member("1","Alice"), Member("2","Bob")]
        write_csv(MEMBERS_CSV, Member.fields, members)
    if not os.path.exists(TRANSACTIONS_CSV):
        write_csv(TRANSACTIONS_CSV, Transaction.fields, [])


# ── Library logic ───────────────────────────────────────
def borrow_book():
    books = read_csv(BOOKS_CSV, Book)
    members = read_csv(MEMBERS_CSV, Member)
    print("\nAvailable books:")
    avail = [b for b in books if b.available == "yes"]
    if not avail: print("  No books available."); return
    for b in avail: print(f"  [{b.id}] {b.title} by {b.author}")
    try:
        bid = input("Book ID to borrow: ").strip()
        book = next((b for b in books if b.id == bid and b.available == "yes"), None)
        if not book: raise ValueError("Invalid or unavailable book ID.")
        mid = input("Member ID: ").strip()
        member = next((m for m in members if m.id == mid), None)
        if not member: raise ValueError("Invalid member ID.")
    except ValueError as e:
        print(f"Error: {e}"); return

    today = datetime.now().strftime("%Y-%m-%d")
    due = (datetime.now() + timedelta(days=BORROW_DAYS)).strftime("%Y-%m-%d")
    txns = read_csv(TRANSACTIONS_CSV, Transaction)
    txn = Transaction(next_id(txns), bid, mid, today, due)
    txns.append(txn)
    book.available = "no"
    write_csv(BOOKS_CSV, Book.fields, books)
    write_csv(TRANSACTIONS_CSV, Transaction.fields, txns)
    print(f"✔ '{book.title}' borrowed by {member.name}. Due: {due}")


def return_book():
    txns = read_csv(TRANSACTIONS_CSV, Transaction)
    books = read_csv(BOOKS_CSV, Book)
    open_txns = [t for t in txns if t.return_date == ""]
    if not open_txns: print("\nNo open transactions."); return
    print("\nOpen borrows:")
    for t in open_txns:
        book = next((b for b in books if b.id == t.book_id), None)
        print(f"  [Txn {t.id}] Book: {book.title if book else t.book_id}, Due: {t.due_date}")
    try:
        tid = input("Transaction ID to return: ").strip()
        txn = next((t for t in open_txns if t.id == tid), None)
        if not txn: raise ValueError("Invalid transaction ID.")
    except ValueError as e:
        print(f"Error: {e}"); return

    today = datetime.now()
    due = datetime.strptime(txn.due_date, "%Y-%m-%d")
    late_days = max((today - due).days, 0)
    fee = late_days * LATE_FEE_PER_DAY
    txn.return_date = today.strftime("%Y-%m-%d")
    txn.late_fee = str(fee)
    book = next((b for b in books if b.id == txn.book_id), None)
    if book: book.available = "yes"
    write_csv(BOOKS_CSV, Book.fields, books)
    write_csv(TRANSACTIONS_CSV, Transaction.fields, txns)
    print(f"✔ Book returned. Late days: {late_days}, Fee: Rs {fee:.2f}")


def add_book():
    books = read_csv(BOOKS_CSV, Book)
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    if not title or not author: print("Error: title and author required."); return
    book = Book(next_id(books), title, author)
    books.append(book)
    write_csv(BOOKS_CSV, Book.fields, books)
    print(f"✔ Book added with ID {book.id}")


def add_member():
    members = read_csv(MEMBERS_CSV, Member)
    name = input("Name: ").strip()
    if not name: print("Error: name required."); return
    member = Member(next_id(members), name)
    members.append(member)
    write_csv(MEMBERS_CSV, Member.fields, members)
    print(f"✔ Member added with ID {member.id}")


def view_books():
    books = read_csv(BOOKS_CSV, Book)
    print(f"\n{'ID':<4} {'Title':<30} {'Author':<25} {'Available'}")
    print("-" * 70)
    for b in books: print(f"{b.id:<4} {b.title:<30} {b.author:<25} {b.available}")


def view_members():
    members = read_csv(MEMBERS_CSV, Member)
    print(f"\n{'ID':<4} {'Name'}")
    print("-" * 20)
    for m in members: print(f"{m.id:<4} {m.name}")


def view_transactions():
    txns = read_csv(TRANSACTIONS_CSV, Transaction)
    print(f"\n{'ID':<4} {'Book':<6} {'Member':<8} {'Borrowed':<12} {'Due':<12} {'Returned':<12} {'Fee'}")
    print("-" * 75)
    for t in txns:
        print(f"{t.id:<4} {t.book_id:<6} {t.member_id:<8} {t.borrow_date:<12} {t.due_date:<12} {t.return_date:<12} Rs {t.late_fee}")


# ── CLI Menu ────────────────────────────────────────────
def main():
    seed()
    menu = """
========== Library Manager ==========
1. View Books      5. Borrow Book
2. View Members    6. Return Book
3. Add Book        7. View Transactions
4. Add Member      0. Exit
======================================"""
    actions = {"1": view_books, "2": view_members, "3": add_book,
               "4": add_member, "5": borrow_book, "6": return_book, "7": view_transactions}
    while True:
        print(menu)
        choice = input("Choice: ").strip()
        if choice == "0": print("Goodbye!"); break
        action = actions.get(choice)
        if action: action()
        else: print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
