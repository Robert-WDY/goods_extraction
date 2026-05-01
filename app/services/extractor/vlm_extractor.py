class VLMExtractor:
    """多模态模型接口占位。用于判断单品/多品/套装/材质/价格图。"""

    def analyze_image(self, image_uri: str) -> dict:
        return {
            "image_business_type": "unknown",
            "product_count": None,
            "visible_products": [],
            "quality_problem": None,
            "needs_review": True,
        }
