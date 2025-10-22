"""
sql_python_all_problems.py
Beginner-friendly single-file solutions for multiple SQL+Python exam-style problems.
Requires: mysql-connector-python
Run: python sql_python_all_problems.py
"""

import mysql.connector
from mysql.connector import errorcode
from datetime import datetime, timedelta

# ----- UPDATE THESE BEFORE RUNNING -----
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "yourpassword",   # <- change this
    "database": "examdb"          # script will create this DB if missing
}
# ---------------------------------------

def connect_create_db(config):
    # Connect initially without database (to create it if needed)
    temp = config.copy()
    db_name = temp.pop("database", None)
    conn = mysql.connector.connect(**temp)
    cur = conn.cursor()
    if db_name:
        cur.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
        conn.database = db_name
    return conn, cur

def safe_drop_table(cur, table_name):
    try:
        cur.execute(f"DROP TABLE IF EXISTS {table_name}")
    except Exception:
        pass

def solve_student_performance(cur, conn):
    """
    Problem 1: Student Performance Analyzer
    - Create table students
    - Insert sample data
    - Select records > average
    - Update grade based on marks
    - Display grouped by grade
    """
    print("\n--- Problem 1: Student Performance Analyzer ---")
    safe_drop_table(cur, "students")
    cur.execute("""
    CREATE TABLE students (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(50),
        marks INT,
        subject VARCHAR(50),
        grade VARCHAR(2)
    )
    """)
    # Insert sample data
    sample = [
        ("Aisha", 92, "Math"),
        ("Rohan", 85, "Physics"),
        ("Priya", 76, "Chemistry"),
        ("Vikram", 68, "Math"),
        ("Sara", 88, "Bio"),
        ("Arjun", 55, "Chemistry"),
        ("Meera", 99, "Math"),
        ("Dev", 73, "Physics"),
        ("Kiran", 81, "Bio"),
        ("Neha", 64, "Chemistry")
    ]
    cur.executemany("INSERT INTO students (name, marks, subject) VALUES (%s,%s,%s)", sample)
    conn.commit()

    # Fetch average
    cur.execute("SELECT AVG(marks) FROM students")
    avg_marks = cur.fetchone()[0]
    print(f"Average marks = {avg_marks:.2f}")

    # Select students above average
    cur.execute("SELECT id,name,marks,subject FROM students WHERE marks > %s", (avg_marks,))
    rows = cur.fetchall()
    print("Students above average:")
    for r in rows:
        print(r)

    # Update grade using Python logic
    cur.execute("SELECT id,marks FROM students")
    for sid, marks in cur.fetchall():
        if marks >= 90:
            g = "A"
        elif marks >= 80:
            g = "B"
        elif marks >= 70:
            g = "C"
        else:
            g = "D"
        cur.execute("UPDATE students SET grade=%s WHERE id=%s", (g, sid))
    conn.commit()

    # Display students ordered by grade
    cur.execute("SELECT id,name,marks,grade FROM students ORDER BY grade, marks DESC")
    print("Students grouped by grade (grade, highest marks first):")
    for r in cur.fetchall():
        print(r)

def solve_employee_mgmt(cur, conn):
    """
    Problem 2: Employee Management System
    - Create employees table
    - Insert sample employees
    - Increase salary by 10% for IT dept
    - Delete employees salary < 30000
    - Show dept-wise sum and average salary
    """
    print("\n--- Problem 2: Employee Management System ---")
    safe_drop_table(cur, "employees")
    cur.execute("""
    CREATE TABLE employees (
        emp_id INT AUTO_INCREMENT PRIMARY KEY,
        emp_name VARCHAR(50),
        dept VARCHAR(30),
        salary FLOAT
    )
    """)
    employees = [
        ("Rita","IT",50000),("Sam","HR",32000),("Liam","IT",40000),("Mona","Sales",28000),
        ("Isha","Finance",35000),("Raj","IT",29000),("Tony","Sales",45000),("Zara","HR",27000),
        ("Gita","Finance",60000),("Omar","IT",70000)
    ]
    cur.executemany("INSERT INTO employees (emp_name,dept,salary) VALUES (%s,%s,%s)", employees)
    conn.commit()
    # Increase salary by 10% for IT
    cur.execute("UPDATE employees SET salary = salary * 1.10 WHERE dept = %s", ("IT",))
    conn.commit()
    print("Salaries increased by 10% for IT department.")

    # Delete employees whose salary < 30000
    cur.execute("DELETE FROM employees WHERE salary < %s", (30000,))
    deleted = cur.rowcount
    conn.commit()
    print(f"Deleted {deleted} employee(s) with salary < 30000.")

    # Dept-wise sum and average
    cur.execute("SELECT dept, SUM(salary), AVG(salary) FROM employees GROUP BY dept")
    print("Department - Total Salary - Average Salary")
    for row in cur.fetchall():
        print(row)

def solve_online_shopping(cur, conn):
    """
    Problem 3: Online Shopping Database
    - Create customers, products, orders
    - Insert sample data
    - Display total purchase per customer (JOIN)
    - Show customer who spent maximum
    """
    print("\n--- Problem 3: Online Shopping Database ---")
    for t in ("orders","products","customers"):
        safe_drop_table(cur, t)
    cur.execute("""CREATE TABLE customers (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50), city VARCHAR(50))""")
    cur.execute("""CREATE TABLE products (pid INT AUTO_INCREMENT PRIMARY KEY, pname VARCHAR(50), price FLOAT)""")
    cur.execute("""CREATE TABLE orders (oid INT AUTO_INCREMENT PRIMARY KEY, cid INT, pid INT, quantity INT,
                   FOREIGN KEY (cid) REFERENCES customers(id),
                   FOREIGN KEY (pid) REFERENCES products(pid))""")
    conn.commit()

    customers = [("Anil","Mumbai"),("Bina","Delhi"),("Chetan","Pune")]
    products = [("Laptop",45000),("Mouse",500),("Keyboard",1200),("Monitor",8000)]
    cur.executemany("INSERT INTO customers (name,city) VALUES (%s,%s)", customers)
    cur.executemany("INSERT INTO products (pname,price) VALUES (%s,%s)", products)
    conn.commit()

    # Insert orders: (cid, pid, qty)
    orders = [(1,1,1),(1,2,2),(2,3,1),(3,1,1),(2,4,2),(3,2,5)]
    cur.executemany("INSERT INTO orders (cid,pid,quantity) VALUES (%s,%s,%s)", orders)
    conn.commit()

    # Total purchase per customer
    cur.execute("""
    SELECT c.id, c.name, SUM(p.price * o.quantity) AS total_spent
    FROM customers c
    JOIN orders o ON c.id = o.cid
    JOIN products p ON o.pid = p.pid
    GROUP BY c.id, c.name
    """)
    print("Customer totals:")
    totals = cur.fetchall()
    for t in totals:
        print(t)

    # Customer who spent maximum
    if totals:
        max_customer = max(totals, key=lambda x: x[2])
        print("Customer who spent the maximum:", max_customer)

def solve_library_mgmt(cur, conn):
    """
    Problem 4: Library Management System
    - Create books, members, issue tables
    - Functions to issue, return, list issued, members never borrowed
    """
    print("\n--- Problem 4: Library Management System ---")
    for t in ("issue","members","books"):
        safe_drop_table(cur, t)
    cur.execute("""CREATE TABLE books (book_id INT AUTO_INCREMENT PRIMARY KEY, title VARCHAR(100), author VARCHAR(50), copies INT)""")
    cur.execute("""CREATE TABLE members (mid INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50), city VARCHAR(50))""")
    cur.execute("""CREATE TABLE issue (id INT AUTO_INCREMENT PRIMARY KEY, mid INT, book_id INT, issue_date DATE, return_date DATE,
                   FOREIGN KEY (mid) REFERENCES members(mid),
                   FOREIGN KEY (book_id) REFERENCES books(book_id))""")
    conn.commit()

    books = [("Intro to Python","A. Kumar",3),("DBMS Concepts","R. Sharma",2),("Data Structures","L. Singh",1)]
    members = [("Rahul","Mumbai"),("Simran","Delhi"),("Anaya","Pune")]
    cur.executemany("INSERT INTO books (title,author,copies) VALUES (%s,%s,%s)", books)
    cur.executemany("INSERT INTO members (name,city) VALUES (%s,%s)", members)
    conn.commit()

    # Utility functions (implemented as inline Python functions)
    def issue_book(mid, book_id):
        # Check copies
        cur.execute("SELECT copies FROM books WHERE book_id=%s", (book_id,))
        row = cur.fetchone()
        if not row:
            print("Book not found.")
            return
        copies = row[0]
        if copies <= 0:
            print("No copies available to issue.")
            return
        cur.execute("INSERT INTO issue (mid,book_id,issue_date,return_date) VALUES (%s,%s,%s,%s)",
                    (mid, book_id, datetime.today().date(), None))
        cur.execute("UPDATE books SET copies = copies - 1 WHERE book_id=%s", (book_id,))
        conn.commit()
        print(f"Issued book_id {book_id} to member {mid}.")

    def return_book(issue_id):
        cur.execute("SELECT book_id FROM issue WHERE id=%s", (issue_id,))
        row = cur.fetchone()
        if not row:
            print("Issue record not found.")
            return
        book_id = row[0]
        cur.execute("UPDATE issue SET return_date=%s WHERE id=%s", (datetime.today().date(), issue_id))
        cur.execute("UPDATE books SET copies = copies + 1 WHERE book_id=%s", (book_id,))
        conn.commit()
        print(f"Returned issue record {issue_id} and increased copies for book {book_id}.")

    # Issue a book to Rahul (mid=1), book_id=1
    issue_book(1,1)
    # Issue another: Anaya (mid=3), book 2
    issue_book(3,2)

    # Show all books currently issued (not returned)
    cur.execute("""
    SELECT i.id, m.name, b.title, i.issue_date
    FROM issue i
    JOIN members m ON i.mid = m.mid
    JOIN books b ON i.book_id = b.book_id
    WHERE i.return_date IS NULL
    """)
    print("Currently issued books:")
    for r in cur.fetchall():
        print(r)

    # Members who have never borrowed
    cur.execute("""
    SELECT name FROM members WHERE mid NOT IN (SELECT DISTINCT mid FROM issue)
    """)
    print("Members who never borrowed a book:")
    for r in cur.fetchall():
        print(r)

    # Return first issue id (if exists)
    cur.execute("SELECT id FROM issue LIMIT 1")
    r = cur.fetchone()
    if r:
        return_book(r[0])

def solve_hospital_db(cur, conn):
    """
    Problem 5: Hospital Database Challenge
    - Create patients, doctors, appointments
    - Display appointments with details (JOIN)
    - Count patients per doctor
    - Update patient city from user-like example
    - Delete patients with no appointments
    """
    print("\n--- Problem 5: Hospital Database ---")
    for t in ("appointments","doctors","patients"):
        safe_drop_table(cur, t)
    cur.execute("""CREATE TABLE patients (pid INT AUTO_INCREMENT PRIMARY KEY, pname VARCHAR(50), disease VARCHAR(50), age INT, city VARCHAR(50))""")
    cur.execute("""CREATE TABLE doctors (did INT AUTO_INCREMENT PRIMARY KEY, dname VARCHAR(50), specialization VARCHAR(50))""")
    cur.execute("""CREATE TABLE appointments (aid INT AUTO_INCREMENT PRIMARY KEY, pid INT, did INT, date DATE,
                   FOREIGN KEY (pid) REFERENCES patients(pid),
                   FOREIGN KEY (did) REFERENCES doctors(did))""")
    conn.commit()

    patients = [("Maya","Flu",28,"Delhi"),("Kunal","Fracture",35,"Mumbai"),("Lata","Diabetes",60,"Pune")]
    doctors = [("Dr. Sharma","Orthopedics"),("Dr. Roy","Physician")]
    cur.executemany("INSERT INTO patients (pname,disease,age,city) VALUES (%s,%s,%s,%s)", patients)
    cur.executemany("INSERT INTO doctors (dname,specialization) VALUES (%s,%s)", doctors)
    conn.commit()
    # appointments: pid,did,date
    appts = [(1,2, datetime.today().date()), (2,1, datetime.today().date() - timedelta(days=1))]
    cur.executemany("INSERT INTO appointments (pid,did,date) VALUES (%s,%s,%s)", appts)
    conn.commit()

    # Display appointments with doctor and patient details
    cur.execute("""
    SELECT a.aid, p.pname, d.dname, d.specialization, a.date
    FROM appointments a
    JOIN patients p ON a.pid = p.pid
    JOIN doctors d ON a.did = d.did
    """)
    print("Appointments with details:")
    for r in cur.fetchall():
        print(r)

    # Count how many patients each doctor treated
    cur.execute("""
    SELECT d.dname, COUNT(DISTINCT a.pid) as patient_count
    FROM doctors d
    LEFT JOIN appointments a ON d.did = a.did
    GROUP BY d.did, d.dname
    """)
    print("Patients per doctor:")
    for r in cur.fetchall():
        print(r)

    # Update patient city dynamically (example)
    # Simulate user: change patient 'Lata' city to 'Nashik'
    cur.execute("UPDATE patients SET city=%s WHERE pname=%s", ("Nashik","Lata"))
    conn.commit()
    print("Updated Lata's city to Nashik")

    # Delete all patients who have NOT booked any appointment
    cur.execute("DELETE FROM patients WHERE pid NOT IN (SELECT DISTINCT pid FROM appointments)")
    deleted = cur.rowcount
    conn.commit()
    print(f"Deleted {deleted} patient(s) with no appointments.")

def solve_bank_transactions(cur, conn):
    """
    Problem 6: Bank Transaction Tracker
    - Create transactions table
    - Insert sample transactions
    - Display current balance per account
    - Find account with highest total deposits
    - Update an incorrect transaction
    - Delete transactions older than a given date
    """
    print("\n--- Problem 6: Bank Transaction Tracker ---")
    safe_drop_table(cur, "transactions")
    cur.execute("""
    CREATE TABLE transactions (
        tid INT AUTO_INCREMENT PRIMARY KEY,
        account_no VARCHAR(30),
        type ENUM('deposit','withdrawal'),
        amount FLOAT,
        date DATE
    )
    """)
    conn.commit()
    # Insert transactions: account_no, type, amount, date
    today = datetime.today().date()
    txns = [
        ("ACC1","deposit",10000,today - timedelta(days=5)),
        ("ACC1","withdrawal",2000,today - timedelta(days=4)),
        ("ACC2","deposit",50000,today - timedelta(days=3)),
        ("ACC2","withdrawal",10000,today - timedelta(days=2)),
        ("ACC3","deposit",7000,today - timedelta(days=60)),  # older txn
        ("ACC3","deposit",3000,today)
    ]
    cur.executemany("INSERT INTO transactions (account_no, type, amount, date) VALUES (%s,%s,%s,%s)", txns)
    conn.commit()

    # Current balance per account: deposits - withdrawals
    cur.execute("""
    SELECT account_no,
           SUM(CASE WHEN type='deposit' THEN amount ELSE 0 END) AS total_deposit,
           SUM(CASE WHEN type='withdrawal' THEN amount ELSE 0 END) AS total_withdrawal,
           SUM(CASE WHEN type='deposit' THEN amount ELSE -amount END) AS balance
    FROM transactions
    GROUP BY account_no
    """)
    print("Account balances:")
    balances = cur.fetchall()
    for b in balances:
        print(b)

    # Account with highest total deposits
    if balances:
        max_acc = max(balances, key=lambda x: x[1])
        print("Account with highest total deposits:", max_acc[0], "deposited", max_acc[1])

    # Update an incorrect transaction amount (example: change tid=1 amount to 12000)
    cur.execute("UPDATE transactions SET amount=%s WHERE tid=%s", (12000,1))
    conn.commit()
    print("Updated transaction tid=1 amount to 12000 (example).")

    # Delete transactions older than 30 days
    cutoff = today - timedelta(days=30)
    cur.execute("DELETE FROM transactions WHERE date < %s", (cutoff,))
    deleted = cur.rowcount
    conn.commit()
    print(f"Deleted {deleted} transaction(s) older than {cutoff}.")

def solve_movie_db(cur, conn):
    """
    Problem 7: Movie Database Analytics
    - Create movies table
    - Insert sample records
    - Fetch top 3 movies per genre (Python logic)
    - Update ratings of movies older than 2010 by -1
    - Delete movies rating < 4
    - Show genre-wise average rating
    """
    print("\n--- Problem 7: Movie Database Analytics ---")
    safe_drop_table(cur, "movies")
    cur.execute("""
    CREATE TABLE movies (
        mid INT AUTO_INCREMENT PRIMARY KEY,
        title VARCHAR(100),
        genre VARCHAR(30),
        rating FLOAT,
        release_year INT
    )
    """)
    movies = [
        ("Space Journey","Sci-Fi",8.7,2015),("Old Galaxy","Sci-Fi",7.2,2005),
        ("Love Story","Romance",6.5,2012),("Heartbeats","Romance",7.9,2009),
        ("Action Blast","Action",8.1,2018),("Action Old","Action",5.0,2003),
        ("Comedy Night","Comedy",4.5,2011),("Funny Kids","Comedy",3.8,2008),
        ("Indie Gem","Drama",9.0,2020),("Sad Tale","Drama",3.5,2006)
    ]
    cur.executemany("INSERT INTO movies (title,genre,rating,release_year) VALUES (%s,%s,%s,%s)", movies)
    conn.commit()

    # Top 3 movies per genre (fetch and compute in Python - simpler for beginners)
    cur.execute("SELECT title,genre,rating FROM movies ORDER BY genre, rating DESC")
    rows = cur.fetchall()
    top_per_genre = {}
    for title, genre, rating in rows:
        top_per_genre.setdefault(genre, [])
        if len(top_per_genre[genre]) < 3:
            top_per_genre[genre].append((title, rating))
    print("Top 3 movies per genre:")
    for g, lst in top_per_genre.items():
        print(g, lst)

    # Decrease rating by 1 for movies older than 2010
    cur.execute("UPDATE movies SET rating = rating - 1 WHERE release_year < %s", (2010,))
    conn.commit()
    print("Decreased rating by 1 for movies older than 2010.")

    # Delete movies with rating < 4
    cur.execute("DELETE FROM movies WHERE rating < %s", (4,))
    deleted = cur.rowcount
    conn.commit()
    print(f"Deleted {deleted} movie(s) with rating < 4.")

    # Genre-wise average rating
    cur.execute("SELECT genre, AVG(rating) FROM movies GROUP BY genre")
    print("Genre-wise average rating:")
    for r in cur.fetchall():
        print(r)

def solve_bonus_student_course(cur, conn):
    """
    Bonus: Student–Course–Teacher Relationship Manager
    - Create students, teachers, courses, enrollment linking tables
    - Insert sample data
    - Display which teacher teaches which student
    - Find courses with max/min number of students
    - Demonstrate ON DELETE CASCADE by dropping a course and showing dependent removals
    """
    print("\n--- Bonus: Student-Course-Teacher Relationship Manager ---")
    for t in ("enrollments","courses","teachers","students"):
        safe_drop_table(cur, t)
    cur.execute("CREATE TABLE students (sid INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50))")
    cur.execute("CREATE TABLE teachers (tid INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(50))")
    # courses has teacher id FK
    cur.execute("""
    CREATE TABLE courses (
        cid INT AUTO_INCREMENT PRIMARY KEY,
        cname VARCHAR(100),
        teacher_id INT,
        FOREIGN KEY (teacher_id) REFERENCES teachers(tid) ON DELETE SET NULL
    )
    """)
    # enrollment links students and courses; cascade deletes when course removed
    cur.execute("""
    CREATE TABLE enrollments (
        id INT AUTO_INCREMENT PRIMARY KEY,
        sid INT,
        cid INT,
        FOREIGN KEY (sid) REFERENCES students(sid),
        FOREIGN KEY (cid) REFERENCES courses(cid) ON DELETE CASCADE
    )
    """)
    conn.commit()

    students = [("Sam",),("Tara",),("Vivek",)]
    teachers = [("Prof. A",),("Prof. B",)]
    cur.executemany("INSERT INTO students (name) VALUES (%s)", students)
    cur.executemany("INSERT INTO teachers (name) VALUES (%s)", teachers)
    conn.commit()

    # Insert courses with teacher references
    cur.execute("INSERT INTO courses (cname, teacher_id) VALUES (%s, %s)", ("DBMS", 1))
    cur.execute("INSERT INTO courses (cname, teacher_id) VALUES (%s, %s)", ("OS", 2))
    conn.commit()

    # Enroll students: Sam->DBMS, Sam->OS, Tara->DBMS
    cur.executemany("INSERT INTO enrollments (sid,cid) VALUES (%s,%s)", [(1,1),(1,2),(2,1)])
    conn.commit()

    # Display which teacher teaches which student (join)
    cur.execute("""
    SELECT s.name AS student, c.cname AS course, t.name AS teacher
    FROM enrollments e
    JOIN students s ON e.sid = s.sid
    JOIN courses c ON e.cid = c.cid
    LEFT JOIN teachers t ON c.teacher_id = t.tid
    """)
    print("Student - Course - Teacher:")
    for r in cur.fetchall():
        print(r)

    # Find course with max/min number of students
    cur.execute("""
    SELECT c.cname, COUNT(e.sid) AS student_count
    FROM courses c
    LEFT JOIN enrollments e ON c.cid = e.cid
    GROUP BY c.cid, c.cname
    """)
    course_counts = cur.fetchall()
    if course_counts:
        max_course = max(course_counts, key=lambda x: x[1])
        min_course = min(course_counts, key=lambda x: x[1])
        print("Course with max students:", max_course)
        print("Course with min students:", min_course)

    # Demonstrate ON DELETE CASCADE: delete course 'OS' (cid=2)
    cur.execute("DELETE FROM courses WHERE cid=%s", (2,))
    conn.commit()
    print("Deleted course with cid=2 (OS). Related enrollments removed due to ON DELETE CASCADE.")
    # Show remaining enrollments
    cur.execute("SELECT * FROM enrollments")
    print("Remaining enrollments:", cur.fetchall())

def main():
    try:
        conn, cur = connect_create_db(DB_CONFIG)
        print("Connected to database:", DB_CONFIG["database"])
    except mysql.connector.Error as err:
        print("Error: Could not connect to MySQL:", err)
        return

    try:
        # Run all problem solvers. Each creates its own tables (names kept unique).
        solve_student_performance(cur, conn)
        solve_employee_mgmt(cur, conn)
        solve_online_shopping(cur, conn)
        solve_library_mgmt(cur, conn)
        solve_hospital_db(cur, conn)
        solve_bank_transactions(cur, conn)
        solve_movie_db(cur, conn)
        solve_bonus_student_course(cur, conn)
    except Exception as e:
        print("An error occurred during execution:", e)
    finally:
        try:
            cur.close()
            conn.close()
            print("\nConnection closed.")
        except:
            pass

if __name__ == "__main__":
    main()
