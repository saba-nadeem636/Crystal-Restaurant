
from pydantic import BaseModel, Field


class Customer(BaseModel):
    name: str = Field(min_length=2)
    phone: str = Field(min_length=10, max_length=15)


class TableBooking(BaseModel):
    customer_name: str = Field(min_length=2)
    phone: str = Field(min_length=10, max_length=15)
    guests: int = Field(gt=0, le=20)
    date: str
    time: str


class Order(BaseModel):
    customer_name: str
    food_item: str
    quantity: int = Field(gt=0)
