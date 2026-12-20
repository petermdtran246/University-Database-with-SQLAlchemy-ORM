from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from CreateDB import Dept, Students

engine = create_engine('sqlite:///univ.db', echo=True)

# Tạo "nhà máy" sản xuất Session gắn với engine
Session = sessionmaker(bind=engine)
session = Session()

# 1. Tạo các object cho bảng Dept (phòng ban)
d1 = Dept(10, 'Accounting')
d2 = Dept(20, 'Research')
d3 = Dept(30, 'Sales')
d4 = Dept(40, 'Operations')

# Dùng merge() trong thực tế nếu sợ chạy lại bị lỗi trùng Primary Key,
# hoặc dùng add_all() đúng như bài giảng của professor:
session.add_all([d1, d2, d3, d4])

# 2. Tạo danh sách object cho bảng Students (đã điền data mẫu)
# Lưu ý: Dept phải là số 10, 20, 30, 40 khớp với khóa chính của bảng Dept!
students_data = [
    Students(1, 'Smith', 'NY', 10),
    Students(2, 'Alice', 'Chicago', 20),
    Students(3, 'Bob', 'Austin', 30),
    Students(4, 'Diana', 'Seattle', 10),
    Students(5, 'Ethan', 'Boston', 40)
]

for stud in students_data:
    session.add(stud)

# 3. Chốt đơn (ghi xuống DB) và đóng phiên
session.commit()
session.close()
print("✅ Sample data inserted successfully!")
