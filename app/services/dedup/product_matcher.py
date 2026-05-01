from app.schemas.product_candidate import ProductCandidate


class ProductMatcher:
    """候选商品去重匹配。

    MVP 规则：
    - 同 supplier + model_code 认为是同一商品。
    - 否则同 normalized_name + spec + supplier 作为弱匹配。
    """

    def match_key(self, cand: ProductCandidate) -> str:
        supplier = cand.supplier or "unknown_supplier"
        if cand.model_code:
            return f"model::{supplier}::{cand.model_code.upper()}"
        name = cand.normalized_name or cand.raw_name or "unknown_name"
        spec = cand.spec or "unknown_spec"
        return f"name::{supplier}::{name}::{spec}"
