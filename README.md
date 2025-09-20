# Gadget Recommendation FastAPI Backend

## Overview
In-memory FastAPI backend for an e-commerce-style gadget recommendation system (phones, laptops, watches, tablets). Provides TF-IDF + cosine similarity and rule-based hybrid recommendations.

## Features
- Dummy dataset: 50 items per category with id, name, category, price, brand, description.
- Endpoints:
  - POST /login (phone + password dummy auth)
  - GET /products
  - POST /like (token + product_id)
  - GET /recommendations (hybrid: liked items -> TF-IDF + rule-based)
  - GET /search?query=...
  - GET /health
- In-memory stores (no DB yet).

## Quick Start
```bash
pip install -e .
uvicorn app.main:app --reload
```

## Example Usage
1. Login
```bash
curl -X POST http://127.0.0.1:8000/login -H 'Content-Type: application/json' -d '{"phone":"+1111111111","password":"password1"}'
```
2. Get products
```bash
curl http://127.0.0.1:8000/products
```
3. Like a product
```bash
curl -X POST http://127.0.0.1:8000/like -H 'Content-Type: application/json' -d '{"token":"<TOKEN>","product_id":1}'
```
4. Get recommendations
```bash
curl "http://127.0.0.1:8000/recommendations?token=<TOKEN>"
```
5. Search
```bash
curl "http://127.0.0.1:8000/search?query=apple"
```

## Project Structure
```
app/
  api/routes.py
  core/auth.py
  data/products.py
  models/schemas.py
  services/recommender.py
  main.py
```

## Extensibility Notes
- Replace in-memory auth and likes with database tables later.
- Persist products externally instead of random generation.
- Could add collaborative filtering or embeddings for better recs.

## License
Educational use.
