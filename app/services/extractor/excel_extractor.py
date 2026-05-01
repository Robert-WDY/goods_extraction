from app.schemas.raw_file import RawFile
from app.schemas.product_candidate import ProductCandidate
from app.services.extractor.base import BaseExtractor


class ExcelExtractor(BaseExtractor):
    """Excel/CSV 抽取器占位。

    后期实现：
    - openpyxl/pandas 读取 sheet。
    - 表头识别与字段映射。
    - 每行生成一个 ProductCandidate。
    - 提取嵌入图片并关联 image_id。
    """

    def extract(self, raw_file: RawFile, **kwargs) -> list[ProductCandidate]:
        return []
