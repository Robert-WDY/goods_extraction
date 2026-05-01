class ImageMatcher:
    """图片去重占位。

    后期实现：
    - pHash / dHash
    - CLIP embedding similarity
    - 同图不同压缩版本合并
    """

    def is_duplicate(self, phash_a: str | None, phash_b: str | None, threshold: int = 5) -> bool:
        if not phash_a or not phash_b or len(phash_a) != len(phash_b):
            return False
        return sum(a != b for a, b in zip(phash_a, phash_b)) <= threshold
