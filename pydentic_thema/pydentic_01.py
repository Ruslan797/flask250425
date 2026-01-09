# from pydantic import BaseModel, EmailStr
#
#
# class Address(BaseModel):
#     id: int
#     country: str
#     city: str
#     street: str
#     post_code: int
#
#
# class User(BaseModel):
#     id: int
#     name: str
#     age: int
#     is_active: bool
#     address: Address
#
#
# address_1 = Address(
#     id=1,
#     country="Germany",
#     city="Berlin",
#     street="2 Awesome St.",
#     post_code=123456
# )
#
#
# vasya = User(
#     id=1,
#     name="Vasya",
#     age=25,
#     is_active=True,
#     address=address_1
# )
#
# print(vasya)
#
# print(vasya.address.street)
#
#
# json_raw_data = """{
#     "name": "Alice",
#     "age": 23,
#     "email": "alice.j@gmail.com",
#     "is_active": true,
#     "address": {
#         "country": "Germany",
#         "city": "Berlin",
#         "street": "38 Awesome St.",
#         "post_code": "0123"
#     }
# }"""
#
#
# print(json_raw_data)


from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    country: str
    post_code: str

class User(BaseModel):
    name: str
    age: int
    email: str
    is_active: bool
    address: Address


json_raw_data = """{
    "name": "Vladimir",
    "age": 31,     
    "email": "vladimir.s@gmail.com",
    "is_active": true,
    "address": {
        "country": "Belarus",
        "city": "Minsk",
        "street": "пр. Независимости, 120", 
        "post_code": "220030"
    }
}"""

user = User.model_validate_json(json_raw_data)

print(user)
print(user.address)

from pydantic import EmailStr


class User(BaseModel):
    name: str
    age: int
    email: EmailStr
    is_active: bool
    address: Address


json_raw_data = """{
    "name": "Alice",
    "age": 25,
    "email": "alice.j@gmail.com",
    "is_active": true,
    "address": {
        "country": "Germany",
        "city": "Berlin",
        "street": "38 Awesome St.",
        "post_code": "0123"
    }
}"""

from pydantic import ValidationError


try:
    user = User.model_validate_json(json_raw_data)
    print(user)
    print("="*100)
    print(user.address.street)
except ValidationError as err:
    print("Validation Error: ", err)


print(user.model_dump_json(indent=4))

# HTTP METHODS:
#   GET -- посмотреть
#   POST -- создать
#   PUT \ PATCH -- обновить
#   DELETE -- удалить

from typing import List, Optional

a: List
b: list


class A:
    model_config = ConfigDict(validate_assignment=True)  # v2 standart

    var: str = Field(default="N/A")
    var_2: Optional[str] = None
