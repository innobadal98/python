from pydantic import BaseModel

class RecordCreate(BaseModel):
    name: str
    email: str
    age: int
