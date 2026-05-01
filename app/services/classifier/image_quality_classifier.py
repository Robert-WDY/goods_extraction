from app.schemas.image_asset import ImageAsset


class ImageQualityClassifier:
    """图片质量检测占位。

    后期建议实现：
    - 分辨率检测
    - Laplacian blur score
    - OCR confidence
    - 亮度/对比度检测
    """

    def classify(self, image: ImageAsset) -> ImageAsset:
        if image.width and image.height:
            if image.width < 300 or image.height < 300:
                image.quality_status = "low_resolution"
                image.quality_score = 0.3
            else:
                image.quality_status = "usable"
                image.quality_score = 0.8
        else:
            image.quality_status = "unknown"
            image.quality_score = 0.5
        return image
