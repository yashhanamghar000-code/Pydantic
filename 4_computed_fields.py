from pydantic import BaseModel,EmailStr,computed_field
from typing import List,Dict

class Employee(BaseModel):

    name: str
    email: EmailStr
    age: int
    salary: float  # Monthly Salary
    experience: float  # Years
    married: bool
    skills: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def annual_salary(self) -> float:
        annual_salary = round(self.salary * 12, 2)
        return annual_salary
    
def update_employee_data(employee: Employee):

    print(employee.name)
    print(employee.age)
    print(employee.skills)
    print(employee.married)
    print('Annual Salary:', employee.annual_salary)
    print('updated')


employee_info = {
    'name': 'yash',
    'email': 'yash@company.com',
    'age': '30',
    'salary': 75000.0,
    'experience': 2.5,
    'married': True,
    'skills': ['Python', 'FastAPI'],
    'contact_details': {
        'phone': '9876543210',
        'emergency': '9876500000'
    }
}

employee1 = Employee(**employee_info)

update_employee_data(employee1)