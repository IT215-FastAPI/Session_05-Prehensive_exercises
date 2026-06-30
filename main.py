from fastapi import FastAPI,status
from pydantic import BaseModel, Field
from data import *

app = FastAPI()

class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    price:float = Field(gt=0)

@app.get("/product", status_code=status.HTTP_200_OK)
def get_products():
    return products

@app.post("/product", status_code=status.HTTP_201_CREATED)
def add_product(product: ProductCreate):
    new_product = {
        "id": len(products) + 1,
        "name": product.name,
        "price": product.price
    }
    products.append(new_product)

    return {
        "status": "success",
        "message": "Tạo mới sản phẩm thành công",
        "data": new_product
    }

@app.delete("/product/{product_id}", status_code=status.HTTP_200_OK, tags=["Products"])
def delete_product(product_id: int):
    for index, product in enumerate(products):
        if product["id"] == product_id:
            products.pop(index)
        return {
            "status": "success",
            "message": "Xóa sản phẩm thành công",
            "data": products
        }
    return {
        "status": "success",
        "detail": "Product not found"
    }
