from typing import List
from database import Base, engine, get_db
from fastapi import Depends, FastAPI, status
from models import BookModel
from schemas import BookCreate, BookResponse
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management System with MySQL")


@app.post(
    "/books", response_model=BookResponse, status_code=status.HTTP_201_CREATED
)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    db_book = BookModel(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


@app.get("/books", response_model=List[BookResponse])
def read_books(db: Session = Depends(get_db)):
    return db.query(BookModel).all()