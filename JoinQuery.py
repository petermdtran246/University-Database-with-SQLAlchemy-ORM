from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from CreateDB import Dept, Students

engine = create_engine('sqlite:///univ.db', echo=False)

with Session(engine) as session:
    print('\nStudents with department names:')

    # Chuẩn SQLAlchemy 2.0: select() + .join()
    stmt = (
        select(Students.Roll, Students.Name, Dept.Dname)
        .join(Dept, Dept.Deptno == Students.Dept)
    )

    # Dùng execute().all() vì đang chọn nhiều cột lẻ từ 2 bảng
    results = session.execute(stmt).all()

    for r in results:
        print(r.Roll, r.Name, r.Dname)
