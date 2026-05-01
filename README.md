# Goods Extraction Framework

这是一个用于“未知格式商品资料自动提取与统一入库”的项目骨架。它面向混合资料包，例如图片、PDF、PPT、Excel、扫描件、价格表、产品册、套装图、材质图等。

核心思想：

```text
Upload ZIP / Folder
  -> File Registry
  -> File Type Classification
  -> Business Type Classification
  -> Format-specific Extraction
  -> Field Normalization
  -> Evidence Storage
  -> Deduplication & Merge
  -> Human Review
  -> Final Product Database
```

## 你后期需要实现的重点

1. `services/classifier/`: 文件类型、业务类型、图片质量分类。
2. `services/extractor/`: 针对图片、PDF、PPT、Excel、文件名、文件夹上下文进行抽取。
3. `services/normalization/`: 统一类目、材质、规格、单位、价格字段。
4. `services/dedup/`: 用型号、名称、供应商、图片相似度、向量相似度做去重合并。
5. `services/review/`: 低置信度候选进入人工复核。
6. `reports/uploaded_file_classification.*`: 当前你上传的 ZIP 文件分类结果。

## 推荐启动顺序

```bash
python scripts/classify_uploaded_zip.py /path/to/找货.zip --out reports/new_classification.csv
python scripts/run_ingestion.py /path/to/找货.zip
```

当前代码是工程骨架，已经实现了基础分类、schema、候选对象结构、字段证据结构和去重接口。OCR、PDF 表格识别、多模态识别、对象存储等模块预留了接口，后续可以逐步接入。
