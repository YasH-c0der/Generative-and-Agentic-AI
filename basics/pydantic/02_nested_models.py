from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class User(BaseModel):
    id: int
    name: str
    address: Address

address = Address(
    city="dsjk",
    state="dghaksj",
    pin='ashdikja'
)

user = User(
    id=23,
    name="dbak",
    address= address
)

print(user)