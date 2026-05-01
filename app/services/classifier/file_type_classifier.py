from pathlib import Path


class FileTypeClassifier:
    IMAGE_EXTS = {"jpg", "jpeg", "png", "webp", "bmp", "gif", "tif", "tiff"}
    PDF_EXTS = {"pdf"}
    SPREADSHEET_EXTS = {"xls", "xlsx", "csv"}
    PRESENTATION_EXTS = {"ppt", "pptx"}
    DOCUMENT_EXTS = {"doc", "docx"}

    def classify(self, path: str, is_dir: bool = False) -> str:
        if is_dir:
            return "directory"
        ext = Path(path).suffix.lower().lstrip(".")
        if ext in self.IMAGE_EXTS:
            return "image"
        if ext in self.PDF_EXTS:
            return "pdf"
        if ext in self.SPREADSHEET_EXTS:
            return "spreadsheet"
        if ext in self.PRESENTATION_EXTS:
            return "presentation"
        if ext in self.DOCUMENT_EXTS:
            return "document"
        return "other"
