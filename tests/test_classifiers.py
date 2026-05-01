from app.services.classifier.file_type_classifier import FileTypeClassifier
from app.services.classifier.business_type_classifier import BusinessTypeClassifier


def test_file_type_classifier():
    c = FileTypeClassifier()
    assert c.classify("a.jpg") == "image"
    assert c.classify("a.pdf") == "pdf"
    assert c.classify("a.xlsx") == "spreadsheet"
    assert c.classify("a.pptx") == "presentation"


def test_business_type_classifier():
    c = BusinessTypeClassifier()
    assert c.classify("2026价格表.xlsx", "spreadsheet") == "price_table_or_product_table"
    assert c.classify("保温杯三件套.jpg", "image") == "set_product_image"
    assert c.classify("热转印打印材料.pdf", "pdf") == "catalog_or_product_pdf"
