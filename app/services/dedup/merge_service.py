from collections import defaultdict
from app.schemas.product import Product
from app.schemas.product_candidate import ProductCandidate
from app.services.dedup.product_matcher import ProductMatcher
from app.services.ingestion.file_registry import stable_id


class MergeService:
    def merge_candidates(self, candidates: list[ProductCandidate]) -> list[Product]:
        groups: dict[str, list[ProductCandidate]] = defaultdict(list)
        matcher = ProductMatcher()
        for cand in candidates:
            groups[matcher.match_key(cand)].append(cand)

        products: list[Product] = []
        for key, group in groups.items():
            best = max(group, key=lambda c: c.confidence)
            product = Product(
                product_id=stable_id("prod", key),
                normalized_name=best.normalized_name or best.raw_name or "未命名商品",
                raw_names=list({c.raw_name for c in group if c.raw_name}),
                category=best.category,
                subcategory=best.subcategory,
                supplier=best.supplier,
                model_code=best.model_code,
                material=best.material,
                spec=best.spec,
                price=best.price,
                unit=best.unit,
                is_set=best.is_set,
                candidate_ids=[c.candidate_id for c in group],
                image_ids=list({img for c in group for img in c.image_ids}),
                overall_confidence=max(c.confidence for c in group),
                review_status="pending",
            )
            products.append(product)
        return products
