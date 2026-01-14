import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("Hello, World!")

from app.db.db import SessionLocal
from app.db.crud import CategoryCRUD, BookCRUD

def main():
    print("Библиотека книг")

    db = SessionLocal()
    
    try:
        print("\nКатегории книг:")

        categories = CategoryCRUD.get_all_categories(db)
        
        if not categories:
            print("В базе данных нет категорий!")
            print("Запустите сначала app/init_db.py для инициализации данных")
            return
        
        for category in categories:
            print(f"\nКатегория: {category.title} (ID: {category.id})")
            print("-" * 30)

            books = BookCRUD.get_books_by_category(db, category.id)
            
            if books:
                for book in books:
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
            
            print(f"Всего категорий: {len(categories)}")
            print(f"Всего книг: {len(all_books)}")
            print(f"Средняя цена книги: {total_price / len(all_books):.2f} руб.")
            print(f"Общая стоимость всех книг: {total_price:.2f} руб.")

            print("\nСамые дорогие книги:")

            sorted_books = sorted(all_books, key=lambda x: x.price, reverse=True)[:3]
            
            for i, book in enumerate(sorted_books, 1):
                category_title = next((cat.title for cat in categories if cat.id == book.category_id), "Неизвестно")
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
    main()
