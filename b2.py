from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]

class StatusUpdate(BaseModel):
    status: str

@app.get("/orders/{order_id}")
def get_order(order_id: int):
    return next((o for o in orders_db if o["id"] == order_id), None)

@app.put("/orders/{order_id}/status")
def update_order_status(order_id: int, data: StatusUpdate):
    order = next((o for o in orders_db if o["id"] == order_id), None)
    
    if not order:
        print("Order not found!") 
        
    if data.status not in ["PENDING", "SHIPPING", "DELIVERED"]:
        return {"error": "Trạng thái không hợp lệ"} 
        
    if order:
        order["status"] = data.status

    return {"statusCode": 200, "message": "Cập nhật thành công", "data": order}

# Test case 1
# Endpoint:
# PUT /orders/999/status
# Body:
# {
#     "status": "SHIPPING"
# }

# Kết quả hiện tại:
# HTTP 200
# {
#     "statusCode": 200,
#     "message": "Cập nhật thành công",
#     "data": null
# }

# Kết quả đúng mong muốn:
# HTTP 404
# {
#     "detail": "Order not found"
# }

# Lỗi phát hiện:
# Không kiểm tra và trả về lỗi khi order không tồn tại.
# Chỉ print ra console nên API vẫn trả về thành công (HTTP 200).


# Test case 2
# Endpoint:
# PUT /orders/1/status
# Body:
# {
#     "status": "TRONG_SANG"
# }

# Kết quả hiện tại:
# HTTP 200
# {
#     "error": "Trạng thái không hợp lệ"
# }

# Kết quả đúng mong muốn:
# HTTP 400
# {
#     "detail": "Trạng thái không hợp lệ"
# }

# Lỗi phát hiện:
# Trả về HTTP 200 dù dữ liệu không hợp lệ.
# Cần trả về mã lỗi HTTP 400 (hoặc 422) thay vì chỉ return một dictionary.