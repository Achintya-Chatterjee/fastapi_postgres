from fastapi import FastAPI, Depends, HTTPException
import services, models, schemas
from db import get_db, engine
from sqlalchemy.orm import Session

app = FastAPI()

@app.get("/books", response_model=list[schemas.Book])
async def get_all_books(db: Session = Depends(get_db)):
    return services.get_books(db)

@app.get("/books/{book_id}", response_model=schemas.Book)
async def get_book_by_id(book_id: int, db: Session = Depends(get_db)):
    book = services.get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Invalid book ID provided")
    return book

@app.post("/books", response_model=schemas.Book)
async def create_new_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return services.create_book(db, book)

@app.put("/books/{book_id}", response_model=schemas.Book)
async def update_book(book_id: int, book: schemas.BookCreate, db: Session = Depends(get_db)):
    updated_book = services.update_book(db, book_id, book)
    if not updated_book:
        raise HTTPException(status_code=404, detail="Invalid book ID provided")
    return updated_book

@app.delete("/books/{book_id}", response_model=schemas.Book)
async def delete_book(book_id: int, db: Session = Depends(get_db)):
    deleted_book = services.delete_book(db, book_id)
    if not deleted_book:
        raise HTTPException(status_code=404, detail="Invalid book ID provided")
    return deleted_book