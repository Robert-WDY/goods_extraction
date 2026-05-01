class BusinessTypeClassifier:
    """基于文件名/路径的第一版规则。后期可以替换成 LLM/VLM 分类器。"""

    def classify(self, decoded_path: str, file_type: str) -> str:
        text = decoded_path.lower()
        if file_type == "directory":
            return "folder_context"
        if file_type == "spreadsheet":
            return "price_table_or_product_table"
        if file_type == "presentation":
            return "catalog_presentation"
        if file_type == "pdf":
            if self._has(text, ["价格", "报价", "价目", "供货价"]):
                return "price_pdf"
            if self._has(text, ["介绍", "产品", "资料", "文档"]):
                return "catalog_or_product_pdf"
            return "pdf_document"
        if file_type == "image":
            if self._has(text, ["价格", "报价", "供货价", "价目"]):
                return "price_image_or_product_with_price"
            if self._has(text, ["套装", "三件套", "情侣套装", "组合"]):
                return "set_product_image"
            if self._has(text, ["材料", "材质", "热转印", "打印", "膜"]):
                return "material_or_process_image"
            if self._has(text, ["奖牌", "奖杯", "奖盘", "挂牌", "盾形", "框式牌", "水晶"]):
                return "award_product_image"
            if self._has(text, ["杯", "保温杯", "玻璃杯", "办公杯"]):
                return "cup_product_image"
            if self._has(text, ["笔记本", "本子"]):
                return "notebook_product_image"
            if self._has(text, ["雨伞", "伞"]):
                return "umbrella_product_image"
            if self._has(text, ["公文包", "包"]):
                return "bag_product_image"
            return "general_product_image"
        return "unknown_business_type"

    @staticmethod
    def _has(text: str, keywords: list[str]) -> bool:
        return any(k in text for k in keywords)
