from __future__ import annotations
from typing import List, Dict, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from app.data.products import PRODUCTS, RULE_BASED_RELATIONS

class RecommenderService:
    def __init__(self):
        # Build corpus using textual fields only (image_url ignored)
        self.products = PRODUCTS
        corpus = [
            f"{p['name']} {p['brand']} {p['category']} {p['description']}" for p in self.products
        ]
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.tfidf_matrix = self.vectorizer.fit_transform(corpus)
        self.id_to_index = {p["id"]: idx for idx, p in enumerate(self.products)}

    def similar_products(self, product_id: int, top_k: int = 10) -> List[Dict]:
        if product_id not in self.id_to_index:
            return []
        idx = self.id_to_index[product_id]
        sims = cosine_similarity(self.tfidf_matrix[idx], self.tfidf_matrix).flatten()
        ranked_indices = sims.argsort()[::-1]
        result = []
        for i in ranked_indices:
            if i == idx:
                continue
            result.append((sims[i], self.products[i]))
            if len(result) >= top_k:
                break
        return [p for _, p in result]

    def search(self, query: str, top_k: int = 20) -> List[Dict]:
        q_vec = self.vectorizer.transform([query])
        sims = cosine_similarity(q_vec, self.tfidf_matrix).flatten()
        ranked_indices = sims.argsort()[::-1][:top_k]
        return [self.products[i] for i in ranked_indices]

    def hybrid_recommendations(self, liked_product_ids: List[int], top_k: int = 15) -> List[Dict]:
        if not liked_product_ids:
            return []
        sim_scores: Dict[int, float] = {}
        brands = set()
        for pid in liked_product_ids:
            if pid not in self.id_to_index:
                continue
            prod = next(p for p in self.products if p["id"] == pid)
            brands.add(prod["brand"])
            idx = self.id_to_index[pid]
            sims = cosine_similarity(self.tfidf_matrix[idx], self.tfidf_matrix).flatten()
            for i, score in enumerate(sims):
                candidate_id = self.products[i]["id"]
                if candidate_id == pid:
                    continue
                sim_scores[candidate_id] = max(sim_scores.get(candidate_id, 0.0), score)
        related_brands = set()
        for b in brands:
            related_brands.update(RULE_BASED_RELATIONS.get(b, []))
        for p in self.products:
            if p["id"] in liked_product_ids:
                continue
            if p["brand"] in related_brands:
                sim_scores[p["id"]] = sim_scores.get(p["id"], 0.0) + 0.15
        ranked = sorted(sim_scores.items(), key=lambda x: x[1], reverse=True)
        recs = []
        for pid, _ in ranked:
            recs.append(next(p for p in self.products if p["id"] == pid))
            if len(recs) >= top_k:
                break
        return recs

recommender_service = RecommenderService()
