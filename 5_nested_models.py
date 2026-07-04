from pydantic import BaseModel


class Address(BaseModel):

    city: str
    state: str
    pin: str


class Employee(BaseModel):

    name: str
    department: str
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
    'department': 'Software Development',
    'age': 24,
    'address': address1
}

employee1 = Employee(**employee_dict)

# Convert the model into a dictionary
temp = employee1.model_dump()

print(temp)
print(type(temp))