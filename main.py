"""
======================================================
BẢNG PHÂN TÍCH TEST CASE - SESSION 07 [VẬN DỤNG CƠ BẢN]
======================================================

TEST CASE 1: Lỗi trả về mã trạng thái "ảo"
- Dữ liệu gửi lên: 
    order_id = 999
- Kết quả hiện tại (Mã HTTP + Body): 
    Mã 200 OK | Body: {"message": "Order not found"}
- Kết quả đúng mong muốn: 
    Mã 404 Not Found | Body: {"detail": "Order not found"}
- Lỗi phát hiện: 
    Hệ thống trả về mã trạng thái thành công (200) thay vì lỗi 404 khi không tìm thấy dữ liệu.

------------------------------------------------------

TEST CASE 2: Lộ thông tin nhạy cảm
- Dữ liệu gửi lên: 
    order_id = 1
- Kết quả hiện tại (Mã HTTP + Body): 
    Mã 200 OK | Body: {"id": 1, "customer_name": "Nguyen Van A", "total_amount": 1500000.0, "profit_margin": 0.25, "supplier_id": "SUP_DELL_01"}
- Kết quả đúng mong muốn: 
    Mã 200 OK | Body: {"id": 1, "customer_name": "Nguyen Van A", "total_amount": 1500000.0}
- Lỗi phát hiện: 
    Lộ thông tin nội bộ cực kỳ nhạy cảm (profit_margin và supplier_id) ra API public.
======================================================
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]

class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str

class OrderPublic(BaseModel):
    id: int
    customer_name: str
    total_amount: float

@app.get("/orders/{order_id}", response_model=OrderPublic)
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order
            
    raise HTTPException(status_code=404, detail="Order not found")