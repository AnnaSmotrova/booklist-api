from pydantic import BaseModel

class BookCreate(BaseModel):
    title: str
    author: str
    publication_year: int

class Book(BookCreate):
    id: int

    class Config:
        orm_mode = True