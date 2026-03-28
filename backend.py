
from fastapi import FastAPI
from models import Book
app = FastAPI()

books = []
@app.get("/")
def read_book():
    if(len(books)==0):
        return {"available":False}
    else:
     return books

@app.get("/books/{title}/{author}")
def provide_book(title: str, author: str):
    for book in books:
        if book.title == title and book.author == author:
            return book
    return "Not found"
@app.post("/books")
def create_book(book : Book):
    for i in books:
        if i.title == book.title and i.author == book.author:
            i.count += 1
            return {"message": "Book count increased", "data": i}

    book.count += 1
    books.append(book)
    return "Book added"
@app.update("/books/{id}/{title}/{author}")
def update_book(id:int , title: str, author: str):
    for book in books:
        if book.id == id:
            book.title = title
            book.author = author
            return book

@app.delete("/books/{id}/{title}/{author}")
def delete_book(id:int , title: str, author: str):
    book = books.pop(id)
    book.title = title
    book.author = author
    return book









