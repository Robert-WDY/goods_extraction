from pathlib import Path


class FolderContextExtractor:
    def extract(self, decoded_path: str) -> dict:
        parent = str(Path(decoded_path).parent)
        parts = [p for p in parent.split('/') if p]
        supplier_hint = parts[-1] if parts else None
        return {
            "folder_context": parent,
            "supplier_hint": supplier_hint,
            "has_price_hint": any(k in parent for k in ["价格", "报价", "供货价"]),
            "has_image_hint": "图片" in parent,
            "has_document_hint": any(k in parent for k in ["文档", "资料", "介绍"]),
        }
