from pydantic import BaseModel


class Transaction(BaseModel):
    name: str
    amount: int
    dueDate: str
    status: str
    category: str

class Wishlist(BaseModel):
    name: str
    price: int
    dueDate: str


class Wallet(BaseModel):
    salaryDue: str
    rentDue: str
    grocery: int
    rent: int
    salary: int
    funds: int
    

