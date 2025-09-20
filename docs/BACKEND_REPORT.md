# Backend Report: Gadget Recommendation API

## 1. Overview
- Stack: Python 3.10+, FastAPI, scikit-learn, Uvicorn
- Architecture: In-memory services, modular packages
- Purpose: Gadget e-commerce backend with recommendations (phones, laptops, watches, tablets)

## 2. Project Structure
```
app/
  api/routes.py         # API endpoints
  core/auth.py          # Dummy auth + likes store
  data/products.py      # Static dataset (80 items) + rule-based relations
  models/schemas.py     # Pydantic models
  services/recommender.py # TF-IDF + Cosine + Hybrid logic
  main.py               # App factory + CORS + health
pyproject.toml          # Dependencies
README.md               # Quick start & usage
```

## 3. Dataset
- 4 categories × 20 = 80 products
- Fields: id, name, category, price, brand, description, liked (bool), image_url (placeholder)
- Stored in `app/data/products.py`

## 4. Authentication & State
- Dummy user store in-memory: `USERS`
- Token generation: random hex via `secrets.token_hex`
- Like storage: `USER_LIKES` mapping phone -> set(product_id)
- No expiry, no DB (demo scope)

## 5. AI / Recommendation Engine
- Location: `app/services/recommender.py`
- Method: Content-based TF-IDF + Cosine Similarity
- Hybrid: Rule-based brand boost (+0.15) from `RULE_BASED_RELATIONS`
- Corpus: name + brand + category + description
- Functions:
  - `similar_products(product_id, top_k)`
  - `search(query, top_k)`
  - `hybrid_recommendations(liked_product_ids, top_k)`

## 6. API Endpoints
- POST `/login` -> token
- GET `/products` -> catalog (with liked=true if token provided)
- POST `/like` -> store liked product
- GET `/recommendations` -> likes-based hybrid recs
- GET `/search` -> TF-IDF search
- GET `/health` -> healthcheck

## 7. CORS & Frontend Integration
- CORS enabled for `http://localhost:8080` and `http://127.0.0.1:8080`
- Designed for Flutter Web frontend

## 8. How to Run
```
source .venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 9. Extensibility / Future Work
- Persist users/likes in DB
- Token expiry & refresh
- Pagination & filtering
- Advanced recommenders (collaborative filtering, embeddings)
- Dockerfile + CI/CD

## 10. Testing Ideas
- Login success/fail
- Like flow and idempotency
- Recommendations empty vs non-empty
- Search relevance on brand/name

## 11. Security Notes
- Demo-only auth, no hashing, no expiry
- Use HTTPS in production and add rate-limiting

