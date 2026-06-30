"""

PHẦN 1: PHÂN TÍCH LỖI

1. Khi gọi GET /products/1, vì sao API trả về 404 Not Found?

Vì route hiện tại được khai báo là:

@app.get("/products/product_id")

FastAPI hiểu "product_id" là một chuỗi cố định trong URL,
không phải là biến.

Do đó chỉ có URL:

GET /products/product_id

mới tồn tại.

Khi người dùng gọi:

GET /products/1

thì FastAPI không tìm thấy endpoint tương ứng nên trả về:

404 Not Found.


2. Dòng code khai báo sai Path Parameter

@app.get("/products/product_id")

Sai vì thiếu dấu {}


3. Vì sao /products/product_id không phải Path Parameter?

Path Parameter trong FastAPI phải đặt trong dấu ngoặc nhọn {}.

Ví dụ:

/products/{product_id}

Nếu không có {}, FastAPI sẽ hiểu đó là đường dẫn cố định.

"""
# code sửa

from fastapi import FastAPI

app = FastAPI()

# Danh sách sản phẩm
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):

    # Duyệt danh sách sản phẩm
    for product in products:

        # Nếu tìm thấy id phù hợp
        if product["id"] == product_id:
            return product

    # Không tìm thấy
    return {
        "message": f"Không tìm thấy sản phẩm có id = {product_id}"
    }


