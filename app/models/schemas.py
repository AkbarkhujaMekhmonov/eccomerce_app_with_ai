from pydantic import BaseModel, Field
from typing import List, Optional

class LoginRequest(BaseModel):
    phone: str = Field(..., example="+1234567890")
    password: str = Field(..., example="secret")

class LoginResponse(BaseModel):
    token: str
    message: str

class Product(BaseModel):
    id: int
    name: str
    category: str
    price: float
    brand: str
    description: str
    liked: bool = False  # optional flag for front-end convenience
    image_url: Optional[str] = None  # public image link / placeholder

class ProductListResponse(BaseModel):
    products: List[Product]

class LikeRequest(BaseModel):
    token: str
    product_id: int

class RecommendationResponse(BaseModel):
    liked_product_ids: List[int]
    recommendations: List[Product]

class SearchResponse(BaseModel):
    query: str
    results: List[Product]
