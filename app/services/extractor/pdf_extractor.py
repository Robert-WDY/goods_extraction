from app.schemas.raw_file import RawFile
from app.schemas.product_candidate import ProductCandidate
from app.services.extractor.base import BaseExtractor


class PDFExtractor(BaseExtractor):
    """PDF 抽取器占位。

    后期实现：
    1. PyMuPDF/pdfplumber 抽文本。
    2. 如果文本少，渲染页面为图片。
    3. OCR 页面图片。
    4. 表格识别。
    5. 生成 ProductCandidate。
    """

    def extract(self, raw_file: RawFile, **kwargs) -> list[ProductCandidate]:
        return []
