from app.schemas.raw_file import RawFile
from app.schemas.product_candidate import ProductCandidate
from app.services.extractor.base import BaseExtractor


class PPTExtractor(BaseExtractor):
    """PPT/PPTX 抽取器占位。

    后期实现：
    - python-pptx 抽取文本框、图片、表格。
    - slide 渲染成图片后走 OCR/VLM。
    - 同一页图片与文字做上下文绑定。
    """

    def extract(self, raw_file: RawFile, **kwargs) -> list[ProductCandidate]:
        return []
