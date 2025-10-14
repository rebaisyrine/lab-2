# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

# Initialize FastAPI app
app = FastAPI(
    title="Product Catalog API",
    description="A simple API for managing a product catalog"
)

# Define Pydantic model for Product
class Product(BaseModel):
    id: int
    name: str
    price: float
    description: Optional[str] = None

# Mock in-memory database
products_db: List[Product] = [
    Product(id=1, name="Laptop", price=999.99, description="High-end gaming laptop"),
    Product(id=2, name="Wireless Mouse", price=29.99, description="Ergonomic wireless mouse"),
    Product(id=3, name="Keyboard", price=59.99),
]

# GET /products
@app.get("/products", response_model=List[Product])
async def list_products():
    """Retrieve a list of all products in the catalog."""
    return products_db

# GET /products/{product_id}
@app.get("/products/{product_id}", response_model=Product)
async def get_product(product_id: int):
    """Retrieve a specific product by its ID."""
    for product in products_db:
        if product.id == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

# POST /products
@app.post("/products", response_model=Product)
async def create_product(product: Product):
    """Add a new product to the catalog."""
    for p in products_db:
        if p.id == product.id:
            raise HTTPException(status_code=400, detail="Product ID already exists")
    products_db.append(product)
    return product
