from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.db.db import get_db
from app.db.crud import BookCRUD, CategoryCRUD
from app.schemas import Book, BookCreate, BookUpdate

router = APIRouter(prefix="/books", tags=["books"])

@router.get("/", response_model=List[Book])
def get_books(
    skip: int = 0,
    limit: int = 100,
    category_id: Optional[int] = Query(None, description="Filter by category ID"),
    db: Session = Depends(get_db)
):
    if category_id:
        books = BookCRUD.get_books_by_category(db, category_id=category_id, skip=skip, limit=limit)
    else:
        books = BookCRUD.get_all_books(db, skip=skip, limit=limit)
    return books

@router.get("/{book_id}", response_model=Book)
def get_book(book_id: int, db: Session = Depends(get_db)):
    db_book = BookCRUD.get_book(db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    db_category = CategoryCRUD.get_category(db, category_id=book.category_id)
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    
    return BookCRUD.create_book(
        db=db,
        title=book.title,
        description=book.description,
        price=book.price,
        category_id=book.category_id,
        url=book.url
    )

@router.put("/{book_id}", response_model=Book)
def update_book(book_id: int, book: BookUpdate, db: Session = Depends(get_db)):
    if book.category_id:
        db_category = CategoryCRUD.get_category(db, category_id=book.category_id)
        if db_category is None:
            raise HTTPException(status_code=404, detail="Category not found")
    
    update_data = book.dict(exclude_unset=True)
    db_book = BookCRUD.update_book(db, book_id=book_id, **update_data)
    
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    
    return db_book

@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = BookCRUD.delete_book(db, book_id=book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted successfully"}