from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional
import random
import string

app = FastAPI()

# 1. Định nghĩa Model với các ràng buộc (Validation)
class StudentRegisterRequest(BaseModel):
    # full_name: Bắt buộc, tối thiểu 3 ký tự
    full_name: str = Field(..., min_length=3, description="Họ tên tối thiểu 3 ký tự")
    
    # email: Đúng định dạng email
    email: EmailStr
    
    # age: Số nguyên, từ 15 đến 60
    age: int = Field(..., ge=15, le=60, description="Tuổi phải từ 15 đến 60")
    
    # phone: Từ 10-11 số, chỉ chứa chữ số (sử dụng regex pattern)
    phone: str = Field(..., min_length=10, max_length=11, pattern=r"^\d+$", 
                       description="Số điện thoại chỉ gồm 10-11 chữ số")
    
    course: str
    
    note: Optional[str] = Field(None, max_length=200)

    @field_validator("full_name")
    @classmethod
    def capitalize_name(cls, v: str) -> str:
        return " ".join(word.capitalize() for word in v.split())

    @field_validator("email")
    @classmethod
    def lowercase_email(cls, v: str) -> str:
        return v.lower()

def generate_reg_code():
    random_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f"STU-{random_part}"

@app.post("/students/register")
def register_student(student: StudentRegisterRequest):
    registration_code = generate_reg_code()
    
    return {
        "message": "Đăng ký học viên thành công",
        "registration_code": registration_code,
        "data": student
    }