# Pipeline Design

## Phase 1: Ingestion

输入 ZIP 或文件夹，生成：

- `raw_files`
- `images`
- `pages`
- `file classification report`

## Phase 2: Extraction

不同类型文件走不同解析器：

| File Type | Parser |
|---|---|
| image | ImageExtractor + OCR + VLM |
| pdf | PDFExtractor + OCR + TableExtractor |
| ppt/pptx | PPTExtractor + slide render + OCR |
| xlsx/csv | ExcelExtractor + HeaderMapper |
| folder/filename | ContextExtractor |

## Phase 3: Normalization

统一字段：

- `product_name`
- `category`
- `subcategory`
- `material`
- `model_code`
- `spec`
- `price`
- `unit`
- `is_set`
- `image_ids`

## Phase 4: Deduplication

优先级：

```text
model_code + supplier
  > normalized_name + supplier + spec
  > image phash similarity
  > semantic similarity
```

## Phase 5: Review

以下情况进入人工复核：

- 低质量图片
- OCR 置信度低
- 一图多商品但无法切分
- Excel 表头无法映射
- 价格冲突
- 型号冲突
- 名称和类目冲突
