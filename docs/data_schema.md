# Data Schema

## raw_files

保存所有原始文件。

```sql
raw_file_id TEXT PRIMARY KEY,
batch_id TEXT,
original_path TEXT,
decoded_path TEXT,
file_type TEXT,
business_type TEXT,
file_hash TEXT,
storage_uri TEXT,
status TEXT,
created_at TIMESTAMP
```

## images

保存所有图片资产。

```sql
image_id TEXT PRIMARY KEY,
raw_file_id TEXT,
page_id TEXT,
image_type TEXT,
storage_uri TEXT,
width INT,
height INT,
phash TEXT,
quality_score FLOAT,
quality_status TEXT
```

## product_candidates

保存机器抽取出来的候选商品。

```sql
candidate_id TEXT PRIMARY KEY,
batch_id TEXT,
raw_file_id TEXT,
raw_name TEXT,
normalized_name TEXT,
category TEXT,
subcategory TEXT,
supplier TEXT,
model_code TEXT,
material TEXT,
spec TEXT,
price NUMERIC,
unit TEXT,
is_set BOOLEAN,
confidence FLOAT,
status TEXT
```

## field_evidence

保存每个字段的证据。

```sql
evidence_id TEXT PRIMARY KEY,
candidate_id TEXT,
field_name TEXT,
extracted_value TEXT,
source_type TEXT,
evidence_text TEXT,
image_id TEXT,
page_id TEXT,
bbox JSONB,
confidence FLOAT
```

## products

最终商品表。

```sql
product_id TEXT PRIMARY KEY,
normalized_name TEXT,
category TEXT,
subcategory TEXT,
supplier TEXT,
model_code TEXT,
material TEXT,
spec TEXT,
price NUMERIC,
unit TEXT,
is_set BOOLEAN,
overall_confidence FLOAT,
review_status TEXT
```

## product_images

商品和图片的多对多关系。

```sql
id BIGSERIAL PRIMARY KEY,
product_id TEXT,
candidate_id TEXT,
image_id TEXT,
relation_type TEXT
```
