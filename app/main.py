import sys
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("Hello, World!")

from app.db.db import SessionLocal, engine, Base
from app.db.crud import CategoryCRUD, BookCRUD

try:
    from app.api import categories, books
    API_AVAILABLE = True
except ImportError as e:
    print(f"API модули не найдены: {e}")
    print("Запуск в режиме CLI без API...")
    API_AVAILABLE = False

if API_AVAILABLE:
    app = FastAPI(title="Book Library API", version="1.0.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(categories.router)
    app.include_router(books.router)

    @app.get("/")
    def read_root():
        return {"message": "Welcome to Book Library API", "status": "running"}

    @app.get("/health")
    def health_check():
        return {"status": "healthy", "service": "book-library-api"}

def main():
    print("Библиотека книг - CLI интерфейс")

    db = SessionLocal()
    
    try:
        print("\nКатегории книг:")

        categories_data = CategoryCRUD.get_all_categories(db)
        
        if not categories_data:
            print("В базе данных нет категорий!")
            print("Запустите сначала app/init_db.py для инициализации данных")
            return
        
        for category in categories_data:
            print(f"\nКатегория: {category.title} (ID: {category.id})")
            print("-" * 30)

            books_data = BookCRUD.get_books_by_category(db, category.id)
            
            if books_data:
                for book in books_data:
                    print(f"     {book.title}")
                    print(f"     Описание: {book.description[:50]}..." if book.description and len(book.description) > 50 else f"     Описание: {book.description or 'Нет описания'}")
                    print(f"     Цена: {book.price:.2f} руб.")
                    print(f"     ID книги: {book.id}")
            else:
                print("  Нет книг в этой категории")
            
            print()

        print("\nОбщая статистика:")
        
        all_books = BookCRUD.get_all_books(db)
        
        if all_books:
            total_price = sum(book.price for book in all_books)
            
            print(f"Всего категорий: {len(categories_data)}")
            print(f"Всего книг: {len(all_books)}")
            print(f"Средняя цена книги: {total_price / len(all_books):.2f} руб.")
            print(f"Общая стоимость всех книг: {total_price:.2f} руб.")

            print("\nСамые дорогие книги:")

            sorted_books = sorted(all_books, key=lambda x: x.price, reverse=True)[:3]
            
            for i, book in enumerate(sorted_books, 1):
                category_title = next((cat.title for cat in categories_data if cat.id == book.category_id), "Неизвестно")
                print(f"{i}. {book.title}")
                print(f"   Категория: {category_title}")
                print(f"   Цена: {book.price:.2f} руб.")
        else:
            print("В базе данных нет книг!")
            print("Запустите сначала app/init_db.py для инициализации данных")

        print("\nВывод данных завершен успешно!")
        
    except Exception as e:
        print(f"Ошибка при получении данных: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "api":
        print("Запуск FastAPI сервера...")
        if not API_AVAILABLE:
            print("Ошибка: API модули не найдены. Убедитесь что созданы файлы:")
            print("  - app/schemas.py")
            print("  - app/api/categories.py")
            print("  - app/api/books.py")
            sys.exit(1)
        import uvicorn
        uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
    else:
        main()