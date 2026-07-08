# Bài tập: Thống kê dữ liệu sách trong thư viện

## Giới thiệu

Bài tập này yêu cầu xây dựng một ứng dụng web nhỏ sử dụng FastAPI để cung cấp các API thống kê dữ liệu về sách trong thư viện. Mục tiêu là thực hành xử lý mảng danh sách để tạo ra dữ liệu tổng hợp, bao gồm đếm số phần tử, thống kê theo điều kiện, lấy dữ liệu không trùng lặp và tìm phần tử lớn nhất theo một tiêu chí.

## Các chức năng đã triển khai

Ứng dụng cung cấp 3 API chính:

1.  **GET /books/statistics**
    *   **Mô tả:** Trả về các số liệu thống kê tổng quan về sách trong thư viện.
    *   **Kết quả ví dụ:**
        ```json
        {
          "total_books": 6,
          "available_books": 4,
          "borrowed_books": 2
        }
        ```

2.  **GET /books/categories**
    *   **Mô tả:** Trả về danh sách các thể loại sách duy nhất (không trùng lặp) hiện có trong thư viện.
    *   **Kết quả ví dụ:**
        ```json
        {
          "categories": [
            "database",
            "network",
            "programming",
            "web"
          ]
        }
        ```

3.  **GET /books/latest**
    *   **Mô tả:** Trả về thông tin chi tiết của cuốn sách có năm xuất bản mới nhất.
    *   **Kết quả ví dụ (khi có sách):**
        ```json
        {
          "id": 6,
          "title": "FastAPI Basic",
          "author": "Nguyen Van A",
          "category": "web",
          "year": 2023,
          "is_available": true
        }
        ```
    *   **Kết quả ví dụ (khi không có sách):**
        ```json
        {
          "message": "No books available"
        }
        ```

## Hướng dẫn chạy chương trình

Để chạy ứng dụng này, bạn cần có Python 3.7+ và cài đặt các thư viện cần thiết.

### 1. Yêu cầu cài đặt

Đảm bảo bạn đã cài đặt `pip` (trình quản lý gói của Python).
Cài đặt FastAPI và Uvicorn (máy chủ ASGI):

```bash
pip install fastapi uvicorn
```

### 2. Chạy ứng dụng

Mở terminal hoặc command prompt, điều hướng đến thư mục chứa file `main.py`, sau đó chạy lệnh sau:

```bash
uvicorn main:app --reload
```

*   `main`: Tên của file Python chứa ứng dụng FastAPI (ví dụ: `main.py`).
*   `app`: Tên của đối tượng FastAPI trong file (`app = FastAPI()`).
*   `--reload`: Tùy chọn này cho phép ứng dụng tự động khởi động lại khi có thay đổi trong mã nguồn (hữu ích cho quá trình phát triển).

### 3. Truy cập API

Sau khi ứng dụng chạy, bạn có thể truy cập các API qua trình duyệt hoặc công cụ như Postman/Insomnia:

*   **Swagger UI (giao diện tài liệu API tự động):** Mở trình duyệt và truy cập `http://127.0.0.1:8000/docs`
*   **API thống kê:** `http://127.0.0.1:8000/books/statistics`
*   **API thể loại:** `http://127.0.0.1:8000/books/categories`
*   **API sách mới nhất:** `http://127.0.0.1:8000/books/latest`
