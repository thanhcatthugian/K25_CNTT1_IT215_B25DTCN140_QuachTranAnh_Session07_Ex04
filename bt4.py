from fastapi import FastAPI,HTTPException,status,Path,Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from datetime import datetime

app=FastAPI()


def create_response(
        status_code:int,
        message:str,
        success: bool = False,
        data = None,
        errors = None,
        path = ""
    ):
    return JSONResponse(
        status_code= status_code,
        content={
            "success":success,
            "statusCode": status_code,
            "message": message,
            "data": data,
            "errors": errors,
            "timestamp": datetime.utcnow().isoformat()+"Z",
            "path": path
        }
    )

orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]


@app.get("/orders/{order_id}/payment")


def show_order_through_id(order_id:int=Path(...)):
    for i in orders_list:
        if i["id"]==order_id:
            return{
                "messege":"San pham duoc tim thay theo ma",
                "data": i
            }
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail= "Khong tim thay san pham co chua ma tuong ung"
        )
    
@app.exception_handler(RequestValidationError)
def validation_excpetion_handler(request:Request,exc:RequestValidationError):
    return create_response(
        status_code=422,
        message="Du lieu gui len khong hop le",
        errors=exc.errors(),
        path=request.url.path
    )

@app.exception_handler(HTTPException)
def http_exception_handler(request:Request,exc:HTTPException):
    return create_response(
        status_code=exc.status_code,
        message=exc.detail,
        path = request.url.path
    )

@app.exception_handler(Exception)

def global_exception_handler(request:Request,exc:Exception):
    print(f"[INTERNAL ERROR] Path: {request.url.path} | {str(exc)}")
    return create_response(
        status_code=500,
        message="he thong gap su co vui long thu lai sau",
        path = request.app.path
    )


'''
Phần 1: Phân tích & Đề xuất đa giải pháp
Phân tích Input/Output: Xác định rõ Input bài toán nhận gì và Output thành công/thất bại trả về kết quả gì.
    input: id giao dịch cần tìm
    output:
        trùng id:
            trả về thông tin giao dịch
        không có id nào khớp:
            trả về lỗi 404
Đề xuất tối thiểu 2 giải pháp:
Giải pháp 1: Lưu dữ liệu dạng List và cách duyệt mảng để tìm kiếm.
Giải pháp 2: Lưu dữ liệu dạng Dict và cách tra cứu trực tiếp qua Key.
Phần 2: So sánh & Lựa chọn giải pháp
Học viên lập bảng so sánh chi tiết:

Tiêu chí

Giải pháp 1: Duyệt List
Tốc độ tìm kiếm

lâu 

Bộ nhớ tiêu hao

nhiều

Độ dễ hiểu

cao

Khả năng bảo trì

thấp
Bối cảnh phù hợp

không phù hợp 
Giải pháp 2: Dùng Dict

Tốc độ tìm kiếm

nhanh

Bộ nhớ tiêu hao

ít

Độ dễ hiểu

cao

Khả năng bảo trì

cao

Bối cảnh phù hợp

phù hợp 
 

Kết luận lựa chọn: Nêu rõ lý do lựa chọn giải pháp nào tối ưu hơn cho hệ thống dữ liệu lớn.
    Với số lượng lớn dữ liệu nên dùng dict, có thể cài id làm key cho dict từ đó có thể gọi key sẽ nhanh hơn là tạo list và duyệt bằng vòng for 
'''