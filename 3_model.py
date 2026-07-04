from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict


class Employee(BaseModel):

    name: str
    email: EmailStr
    age: int
    salary: float
    married: bool
    skills: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls, model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Employees older than 60 must have an emergency contact')
        return model


def update_employee_data(employee: Employee):

    print(employee.name)
    print(employee.age)
    print(employee.skills)
    print(employee.married)
    print('updated')


employee_info = {
    'name': 'yash',
    'email': 'yash@company.com',
    'age': '65',
    'salary': 75000.0,
    'married': True,
    'skills': ['Python', 'FastAPI'],
    'contact_details': {
        'phone': '9876543210',
        'emergency': '9876500000'
    }
}

employee1 = Employee(**employee_info)

update_employee_data(employee1)