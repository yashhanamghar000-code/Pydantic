from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import List, Dict


class Employee(BaseModel):

    name: str
    email: EmailStr
    age: int
    salary: float
    married: bool
    skills: List[str]
    contact_details: Dict[str, str]

    @field_validator('email')
    @classmethod
    def email_validator(cls, value):

        valid_domains = ['company.com', 'employee.com']
        # yash@company.com
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError('Not a valid company email domain')

        return value

    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()

    @field_validator('age', mode='after')
    @classmethod
    def validate_age(cls, value):
        if 18 <= value <= 65:
            return value
        else:
            raise ValueError('Age should be between 18 and 65')


def update_employee_data(employee: Employee):

    print(employee.name)
    print(employee.age)
    print(employee.skills)
    print(employee.married)
    print('updated')


employee_info = {
    'name': 'yash',
    'email': 'yash@company.com',
    'age': '30',
    'salary': 75000.0,
    'married': True,
    'skills': ['Python', 'FastAPI'],
    'contact_details': {
        'phone': '9876543210'
    }
}

employee1 = Employee(**employee_info)  # validation -> type coercion

update_employee_data(employee1)