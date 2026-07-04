# Type - 1
"""
def insert_employee_data(name, age):

    print(name)
    print(age)
    print('Inserted into Employee Database')

insert_employee_data('Yash', 'Twenty-Two')
"""

# Type - 2 - Type Hinting
"""
def insert_employee_data(name: str, age: int):

    print(name)
    print(age)
    print('Inserted into Employee Database')

insert_employee_data('Yash', '30')
"""

# Type - 3 - Strict Rules with TypeError
"""
def insert_employee_data(name: str, age: int):

    if type(name) == str and type(age) == int:
        print(name)
        print(age)
        print('Inserted into Employee Database')
    else:
        raise TypeError('Incorrect data type')

insert_employee_data('Yash', 30)
"""

# Problem is type validation and data validation.
# Now we will use Pydantic to solve these problems.
# First install:
# pip install pydantic

from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated


class Employee(BaseModel):

    name: Annotated[
        str,
        Field(
            max_length=50,
            title='Employee Name',
            description='Enter the employee name in less than 50 characters.',
            examples=['Yash', 'Rahul']
        )
    ]

    email: EmailStr

    linkedin_url: AnyUrl

    age: int = Field(gt=18, lt=65)

    salary: Annotated[
        float,
        Field(gt=0, strict=True)
    ]

    married: Annotated[
        bool,
        Field(default=None, description='Is the employee married or not')
    ]

    skills: Annotated[
        Optional[List[str]],
        Field(default=None, max_length=5)
    ]

    contact_details: Dict[str, str]


def update_employee_data(employee: Employee):

    print(employee.name)
    print(employee.age)
    print(employee.skills)
    print(employee.married)
    print(employee.email)
    print('Updated')


employee_info = {
    'name': 'Yash',
    
    'email': 'yash@gmail.com',
    'linkedin_url': 'https://linkedin.com/in/yash',
    'age': '30',
    'salary': 75000.0,
    'contact_details': {
        'phone': '9876543210'
    }
}

employee1 = Employee(**employee_info)

update_employee_data(employee1)