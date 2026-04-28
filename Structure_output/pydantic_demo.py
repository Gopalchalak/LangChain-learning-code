from pydantic import BaseModel, EmailStr, Field

from typing import Optional

class Student(BaseModel):
    name : str = 'nitish'
    age : Optional[int] = None
    mail: EmailStr
    cgpa : float = Field(default=0.0, gt=0.0, lt=10.0, description="CGPA must be between 0.0 and 10.0")



new_student = {"name": "ganesh", 'age': 32, 'mail': 'abc@drf.com', 'cgpa': 7.8}



student = Student(**new_student)

student_dict = dict(student)

print(student_dict['age'])

student_json = student.model_dump_json()

# print(type(Student))
# print(student.name)
# print(student.age)
# print(student.mail)
# print(student.cgpa)