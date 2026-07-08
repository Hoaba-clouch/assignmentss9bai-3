from fastapi import FastAPI

app = FastAPI(
    title="Thống kê dữ liệu sách thư viện",
    description="API cung cấp các thống kê nhanh về sách trong thư viện."
)

# Sample book data
books = [
    {
        "id": 1,
        "title": "Python Programming",
        "author": "John Doe",
        "category": "programming",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web Development Handbook",
        "author": "Jane Smith",
        "category": "web",
        "year": 2019,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database Management",
        "author": "Alice Johnson",
        "category": "database",
        "year": 2021,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Network Security Basics",
        "author": "Bob Brown",
        "category": "network",
        "year": 2018,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Advanced Python",
        "author": "John Doe",
        "category": "programming",
        "year": 2022,
        "is_available": False
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2023,
        "is_available": True
    }
]

@app.get("/books/statistics", summary="Thống kê số lượng sách")
async def get_book_statistics():
    """
    Trả về tổng số sách, số sách có sẵn và số sách đang được mượn.
    """
    total_books = len(books)
    available_books = 0
    borrowed_books = 0

    for book in books:
        if book["is_available"]:
            available_books += 1
        else:
            borrowed_books += 1

    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories", summary="Lấy danh sách các thể loại sách")
async def get_book_categories():
    """
    Trả về danh sách các thể loại sách không trùng lặp.
    """
    unique_categories = set()
    for book in books:
        unique_categories.add(book["category"])
    
    return {"categories": sorted(list(unique_categories))}

@app.get("/books/latest", summary="Lấy cuốn sách mới nhất")
async def get_latest_book():
    """
    Trả về cuốn sách có năm xuất bản mới nhất.
    Nếu danh sách sách rỗng, trả về thông báo phù hợp.
    """
    if not books:
        return {"message": "No books available"}

    latest_book = None
    max_year = -1 # Assuming years are positive

    for book in books:
        if book["year"] > max_year:
            max_year = book["year"]
            latest_book = book
    
    # Return a copy to ensure immutability of the original book data in the list
    return latest_book.copy() if latest_book else {"message": "No books available"}
