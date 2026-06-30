from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr

app = FastAPI(title="Hệ thống xử lý đăng ký học viên")

# Giả lập database lưu trữ danh sách học viên hiện tại (Ứng với bẫy dữ liệu số 3)
students_db = [
    {
        "full_name": "Trần Văn B",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "java",
        "phone": "0123456789"
    }
]

# Định nghĩa Schema để validate Quy tắc 1, Quy tắc 2, Bẫy 1 và Bẫy 2
class StudentCreateSchema(BaseModel):
    full_name: str = Field(..., min_length=3, description="Họ tên bắt buộc, tối thiểu 3 ký tự")
    email: EmailStr = Field(..., description="Email bắt buộc và phải đúng định dạng")
    age: int = Field(..., ge=0, description="Tuổi học viên phải là số dương")
    course: str = Field(..., min_length=1, description="Khóa học đăng ký không được để trống")
    phone: str = Field(..., min_length=10, max_length=11, description="Số điện thoại từ 10-11 số")

@app.post("/students", status_code=status.HTTP_201_CREATED)
def register_student(student_in: StudentCreateSchema):
    # Bẫy số 3: Kiểm tra xem email đã tồn tại trong hệ thống hay chưa
    for student in students_db:
        if student["email"] == student_in.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email đã tồn tại trong hệ thống"
            )
            
    # Nếu vượt qua tất cả validation, tiến hành nạp học viên mới vào DB
    new_student = student_in.model_dump()
    students_db.append(new_student)
    
    return {
        "message": "Đăng ký học viên thành công!",
        "student": new_student
    }

@app.get("/students")
def get_all_students():
    return {"total": len(students_db), "data": students_db}