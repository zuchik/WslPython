from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.db import models

class CategoryCRUD:
    @staticmethod
    def create_category(db: Session, title: str):
        db_category = models.Category(title=title)
        db.add(db_category)
        db.commit()
        db.refresh(db_category)
        return db_category
    
    @staticmethod
    def get_category(db: Session, category_id: int):
        return db.query(models.Category).filter(models.Category.id == category_id).first()
    
    @staticmethod
    def get_category_by_title(db: Session, title: str):
        return db.query(models.Category).filter(models.Category.title == title).first()
    
    @staticmethod
    def get_all_categories(db: Session, skip: int = 0, limit: int = 100):
        return db.query(models.Category).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_category(db: Session, category_id: int, title: str):
        db_category = db.query(models.Category).filter(models.Category.id == category_id).first()
        if db_category:
            db_category.title = title
            db.commit()
            db.refresh(db_category)
        return db_category
    
    @staticmethod
    def delete_category(db: Session, category_id: int):
        db_category = db.query(models.Category).filter(models.Category.id == category_id).first()
        if db_category:
            db.delete(db_category)
            db.commit()
        return db_category

class BookCRUD:
    @staticmethod
    def create_book(db: Session, title: str, description: str, price: float, category_id: int, url: str = ""):
        db_book = models.Book(
            title=title,
            description=description,
            price=price,
            category_id=category_id,
            url=url
        )
        db.add(db_book)
        db.commit()
        db.refresh(db_book)
        return db_book
    
    @staticmethod
    def get_book(db: Session, book_id: int):
        return db.query(models.Book).filter(models.Book.id == book_id).first()
    
    @staticmethod
    def get_all_books(db: Session, skip: int = 0, limit: int = 100):
        return db.query(models.Book).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_books_by_category(db: Session, category_id: int, skip: int = 0, limit: int = 100):
        return db.query(models.Book).filter(models.Book.category_id == category_id).offset(skip).limit(limit).all()
    
    @staticmethod
    def update_book(db: Session, book_id: int, **kwargs):
        db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
        if db_book:
            for key, value in kwargs.items():
                if hasattr(db_book, key):
                    setattr(db_book, key, value)
            db.commit()
            db.refresh(db_book)
        return db_book
    
    @staticmethod
    def delete_book(db: Session, book_id: int):
        db_book = db.query(models.Book).filter(models.Book.id == book_id).first()
        if db_book:
            db.delete(db_book)
            db.commit()
        return db_book