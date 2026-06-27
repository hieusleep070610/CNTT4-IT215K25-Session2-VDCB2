# Lỗi tên endpoint phải là danh từ số nhiều 
# Nếu gọi /students thì không tìm thấy đường dẫn do đó trả về lỗi 404 not Found
# student[0] chỉ trả về phần tử đầu tiên trong danh sách thay vì toàn bộ

# Sửa
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

# 1. Endpoint đúng theo chuẩn RESTful (số nhiều)
@app.get("/students")
# 2. Tên hàm rõ nghĩa (lấy danh sách sinh viên)
def get_students():
    # 3. Trả về toàn bộ danh sách thay vì chỉ phần tử đầu tiên
    return students