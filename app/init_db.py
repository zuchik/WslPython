import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.db import engine, Base
from app.db.db import SessionLocal
from app.db.crud import CategoryCRUD, BookCRUD

def create_tables():
    Base.metadata.create_all(bind=engine)

def init_data():
    db = SessionLocal()
    
    try:
        print("Создание категорий...")
        
        category1 = CategoryCRUD.create_category(db, title="Фантастика")
        category2 = CategoryCRUD.create_category(db, title="Детективы")
        
        print(f"Категория 1: {category1.title}")
        print(f"Категория 2: {category2.title}")

        print("\nДобавление книг в категорию 'Фантастика'...")
        
        BookCRUD.create_book(
            db=db,
            title="Дюна",
            description="Классический научно-фантастический роман Фрэнка Герберта",
            price=850.50,
            category_id=category1.id,
            url=""
        )
        
        BookCRUD.create_book(
            db=db,
            title="Гиперион",
            description="Фантастический роман Дэна Симмонса",
            price=720.00,
            category_id=category1.id,
            url=""
        )
        
        BookCRUD.create_book(
            db=db,
            title="1984",
            description="Антиутопический роман Джорджа Оруэлла",
            price=650.25,
            category_id=category1.id,
            url=""
        )
        
        BookCRUD.create_book(
            db=db,
            title="Пикник на обочине",
            description="Научно-фантастический роман братьев Стругацких",
            price=580.75,
            category_id=category1.id,
            url=""
        )

        print("Добавление книг в категорию 'Детективы'...")
        
        BookCRUD.create_book(
            db=db,
            title="Убийство в Восточном экспрессе",
            description="Классический детектив Агаты Кристи",
            price=450.00,
            category_id=category2.id,
            url=""
        )
        
        BookCRUD.create_book(
            db=db,
            title="Шерлок Холмс: Собака Баскервилей",
            description="Знаменитый детектив Артура Конан Дойля",
            price=520.30,
            category_id=category2.id,
            url=""
        )
        
        BookCRUD.create_book(
            db=db,
            title="Десять негритят",
            description="Детективный роман Агаты Кристи",
            price=480.50,
            category_id=category2.id,
            url=""
        )
        
        print("\nИнициализация базы данных завершена успешно!")
        
    except Exception as e:
        print(f"Ошибка при инициализации базы данных: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    print("Создание таблиц в базе данных...")
    create_tables()
    print("Добавление начальных данных...")
    init_data()