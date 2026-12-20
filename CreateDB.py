from sqlalchemy import Integer, String, ForeignKey, Column, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# 1. Declarative Base (Bản thiết kế)
class Base(DeclarativeBase):
    pass

# Cách 1 (SQLAlchemy 1.x - dùng Column)
class Dept(Base):
    __tablename__ = "dept"

    Deptno = Column(Integer, primary_key=True)
    Dname = Column(String)

    def __init__(self, Deptno, Dname):
        self.Deptno = Deptno
        self.Dname = Dname

# Cách 2 (SQLAlchemy 2.0 - dùng Mapped + mapped_column)
class Students(Base):
    __tablename__ = "students"

    Roll: Mapped[int] = mapped_column(primary_key=True)
    Name: Mapped[str] = mapped_column(String(50))
    City: Mapped[str] = mapped_column(String(20))
    Dept: Mapped[int] = mapped_column(Integer, ForeignKey("dept.Deptno"))

    # Phải viết hoa khớp đúng tên cột Roll, Name, City, Dept!
    def __init__(self, roll, name, city, dept):
        self.Roll = roll
        self.Name = name
        self.City = city
        self.Dept = dept

# 2. Engine (Kết nối & in SQL ra màn hình với echo=True)
engine = create_engine('sqlite:///univ.db', echo=True)
Base.metadata.create_all(engine)
