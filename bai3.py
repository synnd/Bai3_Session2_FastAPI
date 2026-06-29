#  Báo cáo phân tích
# 1 Input của bài toán là gì?
# Input là danh sách sinh viên được lưu trong biến students.

# 2 Output mong muốn là gì?
# API GET /students/active trả về danh sách các sinh viên có trạng thái đang học.

# 3 Điều kiện nào dùng để xác định sinh viên đang học?
# status == "active"

# 4 Các bước xử lý API GET /students/active.
# Bước 1:
# Nhận request từ người dùng:GET /students/active
# Bước 2:Duyệt qua danh sách students.
# Bước 3:Lọc những sinh viên có:student["status"] == "active
# Bước 4:
# Nếu có dữ liệu trả về danh sách sinh viên.
# Nếu không có  trả về thông báo và danh sách rỗng.

from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def get_active_students():
    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }