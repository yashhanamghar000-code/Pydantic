from pydantic import BaseModel


class Address(BaseModel):

    city: str
    state: str
    pin: str


class Employee(BaseModel):

    name: str
    department: str = 'Software Development'
    age: int
    address: Address


address_dict = {
    'city': 'Pune',
    'state': 'Maharashtra',
    'pin': '411052'
}

address1 = Address(**address_dict)

employee_dict = {
    'name': 'Yash',
    'age': 24,
    'address': address1
}

employee1 = Employee(**employee_dict)

temp = employee1.model_dump(exclude_unset=True)

print(temp)
print(type(temp))