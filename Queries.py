from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from CreateDB import Dept, Students

engine = create_engine('sqlite:///univ.db', echo=False)
Session = sessionmaker(bind=engine)
session = Session()

print('\nStudent whose Roll is 1:')
stmt = select(Students).where(Students.Roll == 1)
students = session.scalars(stmt).all()

for s in students:
    print(s.Roll, s.Name, s.City, s.Dept)

session.close()
