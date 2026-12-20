from sqlalchemy import *
from sqlalchemy.orm import *
from CreateDB import Dept, Students

engine = create_engine('sqlite:///univ.db', echo=True)

# Tạo "nhà máy" sản xuất Session gắn với engine
Session = sessionmaker(bind=engine)
session = Session()

print('\nDepartments: ')

#You have to call the function session.query, you want many rows by saying .all
depts = session.query(Dept).all() 

for d in depts:
    print(d.Deptno, d.Dname)

print('\nAll Studetns: ')

students = session.query(Students).all()

for s in students:
    print(s.Roll, s.Name, s.City, s.Dept)

session.close()
