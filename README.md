# University Database with SQLAlchemy ORM

A modular Python project demonstrating how to build, populate, query, and join a relational SQLite database (`univ.db`) using **SQLAlchemy ORM** (comparing both legacy `1.x` and modern `2.0` styles) on Google Colab.

## Project Structure

```text
.
├── CreateDB.py      # Database schema & ORM models (Dept, Students)
├── Tableinsert.py   # Seed initial data into dept and students tables
├── Retrieve.py      # Retrieve all records (SQLAlchemy 1.x style)
├── Queries.py       # Filter records using select().where() (SQLAlchemy 2.0 style)
├── JoinQuery.py     # Join Students and Dept tables (SQLAlchemy 2.0 style)
└── univ.db          # SQLite database file (generated automatically)
```

## Prerequisites

Install SQLAlchemy (and pandas if inspecting tables in Colab/Jupyter):

```bash
pip install sqlalchemy pandas
```

---

## 1. Define Database Schema (`CreateDB.py`)

Creates the `dept` and `students` tables in `univ.db` using a `DeclarativeBase`.

* `Dept` demonstrates the **SQLAlchemy 1.x** `Column(...)` syntax.
* `Students` demonstrates the **SQLAlchemy 2.0** `Mapped` / `mapped_column` syntax.

```python
%%writefile CreateDB.py
from sqlalchemy import Column, ForeignKey, Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# 1. Declarative Base (Schema blueprint)
class Base(DeclarativeBase):
    pass


# SQLAlchemy 1.x style using Column()
class Dept(Base):
    __tablename__ = "dept"

    Deptno = Column(Integer, primary_key=True)
    Dname = Column(String)

    def __init__(self, Deptno, Dname):
        self.Deptno = Deptno
        self.Dname = Dname


# SQLAlchemy 2.0 style using Mapped and mapped_column()
class Students(Base):
    __tablename__ = "students"

    Roll: Mapped[int] = mapped_column(primary_key=True)
    Name: Mapped[str] = mapped_column(String(50))
    City: Mapped[str] = mapped_column(String(20))
    Dept: Mapped[int] = mapped_column(Integer, ForeignKey("dept.Deptno"))

    # Attribute names must match the column definitions above
    def __init__(self, roll, name, city, dept):
        self.Roll = roll
        self.Name = name
        self.City = city
        self.Dept = dept


# 2. Engine (Database connection; echo=True logs generated SQL)
engine = create_engine("sqlite:///univ.db", echo=True)

if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("Tables created successfully.")
```

---

## 2. Insert Sample Data (`Tableinsert.py`)

Populates the `dept` and `students` tables using a `Session`.

```python
%%writefile Tableinsert.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from CreateDB import Dept, Students

engine = create_engine("sqlite:///univ.db", echo=True)

# Create a Session factory bound to the engine
Session = sessionmaker(bind=engine)
session = Session()

# 1. Create Department objects
d1 = Dept(10, "Accounting")
d2 = Dept(20, "Research")
d3 = Dept(30, "Sales")
d4 = Dept(40, "Operations")

# Use session.merge() instead of add_all()/add() if re-running against existing records
session.add_all([d1, d2, d3, d4])

# 2. Create Student objects (Dept must match existing Deptno primary keys)
students_data = [
    Students(1, "Smith", "NY", 10),
    Students(2, "Alice", "Chicago", 20),
    Students(3, "Bob", "Austin", 30),
    Students(4, "Diana", "Seattle", 10),
    Students(5, "Ethan", "Boston", 40),
]

for stud in students_data:
    session.add(stud)

# 3. Commit transaction to the database and close the session
session.commit()
session.close()
print("Sample data inserted successfully.")
```

### Run Setup & Insert Scripts

```bash
!python CreateDB.py
!python Tableinsert.py
```

---

## 3. Retrieve All Records (`Retrieve.py`)

Fetches and prints all rows from both tables using `session.query().all()` (SQLAlchemy 1.x style).

```python
%%writefile Retrieve.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from CreateDB import Dept, Students

engine = create_engine("sqlite:///univ.db", echo=False)
Session = sessionmaker(bind=engine)
session = Session()

print("\nDepartments:")
depts = session.query(Dept).all()
for d in depts:
    print(d.Deptno, d.Dname)

print("\nAll Students:")
students = session.query(Students).all()
for s in students:
    print(s.Roll, s.Name, s.City, s.Dept)

session.close()
```

```bash
!python Retrieve.py
```

---

## 4. Filter Queries (`Queries.py`)

Filters specific records using the modern SQLAlchemy 2.0 `select().where()` syntax.

```python
%%writefile Queries.py
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from CreateDB import Students

engine = create_engine("sqlite:///univ.db", echo=False)
Session = sessionmaker(bind=engine)
session = Session()

print("\nStudent whose Roll is 1:")
stmt = select(Students).where(Students.Roll == 1)
students = session.scalars(stmt).all()

for s in students:
    print(s.Roll, s.Name, s.City, s.Dept)

session.close()
```

```bash
!python Queries.py
```

---

## 5. Join Tables (`JoinQuery.py`)

Joins `Students` with `Dept` using SQLAlchemy 2.0 `select().join()` and a context manager (`with Session(engine)`).

```python
%%writefile JoinQuery.py
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from CreateDB import Dept, Students

engine = create_engine("sqlite:///univ.db", echo=False)

with Session(engine) as session:
    print("\nStudents with department names:")

    stmt = (
        select(Students.Roll, Students.Name, Dept.Dname)
        .join(Dept, Dept.Deptno == Students.Dept)
    )

    # Use execute().all() when selecting specific columns across multiple tables
    results = session.execute(stmt).all()

    for r in results:
        print(r.Roll, r.Name, r.Dname)
```

```bash
!python JoinQuery.py
```

---

## Inspect Tables with Pandas (Colab / Jupyter)

Optional helper to view the database tables cleanly as DataFrames:

```python
import sqlite3
import pandas as pd

with sqlite3.connect("univ.db") as conn:
    display(pd.read_sql_query("SELECT * FROM dept", conn))
    display(pd.read_sql_query("SELECT * FROM students", conn))
```
