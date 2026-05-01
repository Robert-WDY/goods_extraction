from __future__ import annotations
import argparse
import csv
import re
import zipfile
from pathlib import Path


def decode_zip_name(name: str) -> str:
    def repl(m: re.Match[str]) -> str:
        return chr(int(m.group(1), 16))
    return re.sub(r"#U([0-9a-fA-F]{4})", repl, name)


def file_type(path: str, is_dir: bool) -> str:
    if is_dir:
        return "directory"
    ext = Path(path).suffix.lower().lstrip('.')
    if ext in {"jpg", "jpeg", "png", "webp", "bmp", "gif", "tif", "tiff"}:
        return "image"
    if ext == "pdf":
        return "pdf"
    if ext in {"xls", "xlsx", "csv"}:
        return "spreadsheet"
    if ext in {"ppt", "pptx"}:
        return "presentation"
    if ext in {"doc", "docx"}:
        return "document"
    return "other"


def business_guess(path: str, ftype: str) -> str:
    if ftype == "directory":
        return "folder_context"
    text = path.lower()
    if ftype == "spreadsheet":
        return "price_table_or_product_table"
    if ftype == "pdf":
        if any(k in text for k in ["价格", "报价", "供货价"]):
            return "price_pdf"
        return "catalog_or_product_pdf"
    if ftype == "image":
        if any(k in text for k in ["价格", "报价", "供货价"]):
            return "price_image_or_product_with_price"
        if any(k in text for k in ["套装", "三件套", "情侣套装"]):
            return "set_product_image"
        if any(k in text for k in ["材料", "材质", "热转印", "打印"]):
            return "material_or_process_image"
        return "product_image"
    return "unknown"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("zip_path")
    parser.add_argument("--out", default="reports/file_classification.csv")
    args = parser.parse_args()
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    with zipfile.ZipFile(args.zip_path, "r") as zf:
        for info in zf.infolist():
            decoded = decode_zip_name(info.filename)
            is_dir = info.is_dir() or decoded.endswith('/')
            ftype = file_type(decoded, is_dir)
            rows.append({
                "decoded_path": decoded,
                "file_type": ftype,
                "business_type_guess": business_guess(decoded, ftype),
                "size_bytes": info.file_size,
                "extension": Path(decoded).suffix.lower(),
            })
    with out.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {out}")


if __name__ == "__main__":
    main()
