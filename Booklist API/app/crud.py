from sqlalchemy.orm import Session
from app import models, schemas

def get_books(db: Session, skip: int = 0, limit: int = 100):
    # Показывает знание SQL-запросов через ORM
    return db.query(models.Book).offset(skip).limit(limit).all()

def create_book(db: Session, book: schemas.BookCreate):
    # Создание объекта книги (ООП)
    db_book = models.Book(**book.dict())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)  # Получаем объект с ID из БД
    return db_book