# | STT | Dữ liệu gửi lên   | Kết quả hiện tại (HTTP + Body)                                                | Kết quả đúng mong muốn                                      | Lỗi phát hiện          
# | 1   | `GET /orders/999` | **200 OK**    `{"message":"Order not found"}`                                 | **404 Not Found**    `{"detail":"Order not found"}`         | Sai mã trạng thái HTTP 
# | 2   | `GET /orders/1`   | **200 OK**    Trả về toàn bộ dữ liệu bao gồm `profit_margin` và `supplier_id` | **200 OK**    Chỉ trả `id`, `customer_name`, `total_amount` | Lộ thông tin nhạy cảm  


# code sau sua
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


class OrderPublicResponse(BaseModel):
    id: int
    customer_name: str
    total_amount: float


@app.get(
    "/orders/{order_id}",
    response_model=OrderPublicResponse
)
def get_order_detail(order_id: int):

    for order in orders_db:
        if order["id"] == order_id:
            return order

    raise HTTPException(
        status_code=404,
        detail="Order not found"
    )