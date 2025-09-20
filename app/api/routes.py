from fastapi import APIRouter, HTTPException, Query
from typing import List
from app.models.schemas import (
    LoginRequest,
    LoginResponse,
    ProductListResponse,
    LikeRequest,
    RecommendationResponse,
    SearchResponse,
    Product,
)
from app.core import auth
from app.data.products import PRODUCTS
from app.services.recommender import recommender_service

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
async def login(payload: LoginRequest):
    token = auth.login(payload.phone, payload.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return LoginResponse(token=token, message="Login successful")

@router.get("/products", response_model=ProductListResponse)
async def get_products(token: str | None = None):
    # includes image_url automatically
    liked_ids = set()
    if token:
        phone = auth.get_phone_by_token(token)
        if phone:
            liked_ids = auth.get_likes(phone)
    enriched = []
    for p in PRODUCTS:
        enriched.append(Product(**{**p, "liked": p["id"] in liked_ids}))
    return ProductListResponse(products=enriched)

@router.post("/like")
async def like(payload: LikeRequest):
    phone = auth.get_phone_by_token(payload.token)
    if not phone:
        raise HTTPException(status_code=401, detail="Invalid token")
    if not any(p["id"] == payload.product_id for p in PRODUCTS):
        raise HTTPException(status_code=404, detail="Product not found")
    auth.like_product(phone, payload.product_id)
    return {"message": "Product liked"}

@router.get("/recommendations", response_model=RecommendationResponse)
async def recommendations(token: str = Query(...)):
    phone = auth.get_phone_by_token(token)
    if not phone:
        raise HTTPException(status_code=401, detail="Invalid token")
    liked_ids = list(auth.get_likes(phone))
    recs = recommender_service.hybrid_recommendations(liked_ids)
    rec_models = [Product(**{**p, "liked": p["id"] in liked_ids}) for p in recs]
    return RecommendationResponse(
        liked_product_ids=liked_ids,
        recommendations=rec_models,
    )

@router.get("/search", response_model=SearchResponse)
async def search(query: str = Query(..., min_length=2), token: str | None = None):
    liked_ids = set()
    if token:
        phone = auth.get_phone_by_token(token)
        if phone:
            liked_ids = auth.get_likes(phone)
    results = recommender_service.search(query)
    return SearchResponse(query=query, results=[Product(**{**p, "liked": p["id"] in liked_ids}) for p in results])
