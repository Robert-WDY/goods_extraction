CREATE TABLE IF NOT EXISTS raw_files (
    raw_file_id TEXT PRIMARY KEY,
    batch_id TEXT NOT NULL,
    original_path TEXT,
    decoded_path TEXT,
    file_type TEXT,
    business_type TEXT,
    extension TEXT,
    size_bytes BIGINT,
    file_hash TEXT,
    storage_uri TEXT,
    status TEXT DEFAULT 'registered',
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS images (
    image_id TEXT PRIMARY KEY,
    raw_file_id TEXT REFERENCES raw_files(raw_file_id),
    page_id TEXT,
    image_type TEXT,
    storage_uri TEXT,
    width INT,
    height INT,
    phash TEXT,
    blur_score DOUBLE PRECISION,
    quality_score DOUBLE PRECISION,
    ocr_confidence DOUBLE PRECISION,
    quality_status TEXT,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS product_candidates (
    candidate_id TEXT PRIMARY KEY,
    batch_id TEXT NOT NULL,
    raw_file_id TEXT REFERENCES raw_files(raw_file_id),
    raw_name TEXT,
    normalized_name TEXT,
    category TEXT,
    subcategory TEXT,
    supplier TEXT,
    brand TEXT,
    model_code TEXT,
    material TEXT,
    spec TEXT,
    size TEXT,
    color TEXT,
    price NUMERIC,
    currency TEXT DEFAULT 'CNY',
    unit TEXT,
    is_set BOOLEAN DEFAULT false,
    confidence DOUBLE PRECISION,
    status TEXT,
    reason TEXT,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS field_evidence (
    evidence_id TEXT PRIMARY KEY,
    candidate_id TEXT REFERENCES product_candidates(candidate_id),
    field_name TEXT NOT NULL,
    extracted_value TEXT,
    source_type TEXT,
    evidence_text TEXT,
    image_id TEXT REFERENCES images(image_id),
    page_id TEXT,
    bbox JSONB,
    confidence DOUBLE PRECISION,
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS products (
    product_id TEXT PRIMARY KEY,
    normalized_name TEXT NOT NULL,
    category TEXT,
    subcategory TEXT,
    supplier TEXT,
    brand TEXT,
    model_code TEXT,
    material TEXT,
    spec TEXT,
    price NUMERIC,
    currency TEXT DEFAULT 'CNY',
    unit TEXT,
    is_set BOOLEAN DEFAULT false,
    overall_confidence DOUBLE PRECISION,
    review_status TEXT DEFAULT 'pending',
    created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE IF NOT EXISTS product_images (
    id BIGSERIAL PRIMARY KEY,
    product_id TEXT REFERENCES products(product_id),
    candidate_id TEXT REFERENCES product_candidates(candidate_id),
    image_id TEXT REFERENCES images(image_id),
    relation_type TEXT
);

CREATE INDEX IF NOT EXISTS idx_raw_files_batch ON raw_files(batch_id);
CREATE INDEX IF NOT EXISTS idx_candidates_model ON product_candidates(model_code);
CREATE INDEX IF NOT EXISTS idx_candidates_category ON product_candidates(category);
CREATE INDEX IF NOT EXISTS idx_products_model ON products(model_code);
