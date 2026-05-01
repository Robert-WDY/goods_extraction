# Architecture Design

## 1. 数据流

```text
ZIP Upload
  ↓
Raw File Registry
  ↓
File Type Classifier
  ↓
Business Type Classifier
  ↓
Preprocessor
  ↓
Extractor Router
  ├── ImageExtractor
  ├── PDFExtractor
  ├── PPTExtractor
  ├── ExcelExtractor
  ├── FilenameExtractor
  └── FolderContextExtractor
  ↓
Product Candidate Builder
  ↓
Normalizer
  ↓
Dedup & Merge
  ↓
Review Queue
  ↓
Final Product Store
```

## 2. 分层设计

### File Layer

负责保存原始文件，不修改、不覆盖。

- `raw_file_id`
- 原始路径
- 文件 hash
- 文件类型
- 业务类型初判

### Image Asset Layer

所有图片都先成为独立资产。

- 原始图片
- PDF/PPT 渲染页
- 多商品图裁剪图
- 缩略图

### Candidate Layer

机器抽取出来的结果先进入候选层，不直接变成最终商品。

### Product Layer

通过高置信度规则、人工复核、去重合并后，才进入最终商品表。

## 3. 为什么要 Evidence

每个字段都应该知道来源：

```text
字段值 = value + source + confidence + evidence_text + image/page/bbox
```

这样后期如果价格、材质、型号识别错了，可以追溯到原始文件。
