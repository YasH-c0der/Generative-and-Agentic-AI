from pydantic import BaseModel, Field, field_validator, model_validator, computed_field
from typing import List


class User(BaseModel):
    user_Id: int
    items: list[int]
    total_items: int

    @field_validator('items')
    def check_list(cls, v):
        for item in v:
            if item<5:
                raise ValueError("Value less than 5")
            return v
    
    @model_validator(mode='after')
    def check_total_items(self):
        if len(self.items) != self.total_items:
            raise ValueError("Total items are not correct")
        return self
    
    @computed_field
    @property
    def total_cost(self) -> float:
        return self.total_items*10

user = User(user_Id=2, items=[6,7], total_items=2)

print(f"{user}")