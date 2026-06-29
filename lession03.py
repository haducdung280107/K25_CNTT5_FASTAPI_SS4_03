from fastapi import FastAPI,HTTPException,Query
from typing import Optional
app = FastAPI()
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]
@app.get("/products")
def get_products(
    keyword: Optional[str] = Query(None, description="Tìm sản phẩm theo tên"),
    max_price: Optional[float] = Query(None, description="Lọc sản phẩm theo giá tối đa")
):
    if max_price is not None and max_price < 0:
        raise HTTPException(status_code=400, detail="max_price không được âm")
    matche_product=[]
    for item in products:
        flag=True
        if keyword:
            if keyword.lower() not in item["name"].lower():
                flag=False
        if max_price is not None:
            if item["price"]>max_price:
                flag=False
        if flag==True:
            matche_product.append(item)
    return matche_product

