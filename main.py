from fastapi import FastAPI
from database import SessionLocal
from models import Book
from pydantic import BaseModel #for taking input from user

app = FastAPI()

class BookCreate(BaseModel):
    title: str
    author: str
@app.get("/books")
def get_all_books():
    db = SessionLocal()
    books = db.query(Book).all()
    db.close()
    return {"books": books}

@app.get("/books/{title}")
def get_specific_book(title: str):
    db = SessionLocal()
    book = db.query(Book).filter(Book.title == title).first()
    db.close()
    return {"book": book}
@app.post("/books")
def create_book(book: BookCreate):
    db = SessionLocal()
    new_book = Book(
        title=book.title,
        author=book.author,
        count=1
    )
    existing_book = db.query(Book).filter(Book.title == new_book.title, Book.author == new_book.author).first()
    if existing_book is not None:
        db.close()
        return {"message": "Book already exists"}
    if existing_book is None:
        db.add(new_book)
    db.commit()
    db.close()
    return {"message": "Book added"}

@app.put("/books")
def update_book( book: BookCreate):
    db = SessionLocal()
    existing_book = db.query(Book).filter(Book.title == book.title, Book.author == book.author).first()
    if existing_book is None:
        db.close()
        return {"message": "Book not found"}
    existing_book.title = book.title
    existing_book.author = book.author
    db.commit()
    db.close()
    return {"message": "Book updated"}

@app.put("/books/{title}")
def Borrow_book(title: str):
    db = SessionLocal()
    book = db.query(Book).filter(Book.title == title).first()
    if book is None:
        db.close()
        return {"message": "Book not found"}
    if book.count > 0:
        book.count -= 1
    db.commit()
    db.close()
    return {"message": "Book removed"}
@app.delete("/books/{title}")
def remove_a_book(title: str):
    db = SessionLocal()
    book =  db.query(Book).filter(Book.title == title).first()
    if book is None:
        db.close()
        return {"message": "Book not found"}
    db.delete(book)
    db.commit()
    db.close()
    return {"message": "Book deleted"}




