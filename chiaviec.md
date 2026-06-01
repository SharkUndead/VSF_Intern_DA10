# DA10 - Sprint Planning & Task Breakdown (4 Weeks)

## Team Structure

| Member | Vai trò |
|----------|----------|
| Nguyễn Duy Hiếu | Data Acquisition |
| Đỗ Minh Hiếu | Data Quality |
| Trương Anh Long | Knowledge Engineering |
| Vũ Đức Kiên | Chunking & Embedding |
| Lê Hoàng Đạt | Search Infrastructure |
| Nguyễn Anh Tài | Retrieval & Ranking |
| Nguyễn Ngọc Khánh Duy | API & Evaluation |

---

# SPRINT 1 - Foundation & Architecture

## Mục tiêu
Xây dựng nền móng hệ thống và cho phép toàn bộ team làm việc song song.

---

## Nguyễn Duy Hiếu - Data Acquisition

### Tasks
- Khảo sát nguồn dữ liệu
- Liệt kê website cần crawl
- Xây dựng crawler framework
- Test crawl 3 website mẫu

### Output

```text
source_inventory.xlsx

crawler/
├── hotel_crawler.py
├── faq_crawler.py
└── article_crawler.py
```

---

## Đỗ Minh Hiếu - Data Quality

### Tasks
- Thiết kế data schema
- Định nghĩa cleaning rules
- Định nghĩa validation rules

### Output

```text
data_schema.json

cleaning_rules.md

validation_rules.md
```

---

## Trương Anh Long - Knowledge Engineering

### Tasks
- Thiết kế taxonomy
- Thiết kế ontology
- Thiết kế metadata schema

### Output

```text
taxonomy.yaml

ontology.yaml

metadata_schema.yaml
```

---

## Vũ Đức Kiên - Chunking & Embedding

### Tasks
- Benchmark embedding models
- Benchmark chunking strategies

### Output

```text
embedding_report.md

chunking_report.md
```

---

## Lê Hoàng Đạt - Search Infrastructure

### Tasks
- Setup Elasticsearch
- Setup Qdrant
- Thiết kế Search Architecture

### Output

```text
docker-compose.yml

search_architecture.drawio
```

---

## Nguyễn Anh Tài - Retrieval & Ranking

### Tasks
- Nghiên cứu Hybrid Search
- Thiết kế Query Flow
- Thiết kế Ranking Pipeline

### Output

```text
retrieval_design.md
```

---

## Nguyễn Ngọc Khánh Duy - API & Evaluation

### Tasks
- Thiết kế API Contract
- Thiết kế Evaluation Dataset
- Thiết kế Monitoring Plan

### Output

```text
api_contract.yaml

evaluation_plan.md
```

---

# SPRINT 2 - Module Development

## Mục tiêu
Từng module chạy được độc lập bằng mock data.

---

## Nguyễn Duy Hiếu

### Tasks
- Crawl Hotel
- Crawl Resort
- Crawl Villa

### Output

```text
raw_hotels.json
raw_resorts.json
raw_villas.json
```

---

## Đỗ Minh Hiếu

### Tasks
- Xây dựng Cleaning Pipeline
- Xây dựng Validation Pipeline
- Xây dựng Deduplication

### Output

```text
clean_pipeline.py

validation_pipeline.py
```

---

## Trương Anh Long

### Tasks
- Metadata Extraction
- Entity Tagging
- Ontology Mapping

### Output

```text
metadata_pipeline.py

ontology_mapper.py
```

---

## Vũ Đức Kiên

### Tasks
- Chunking Service
- Embedding Service

### Output

```text
chunk_service.py

embedding_service.py
```

---

## Lê Hoàng Đạt

### Tasks
- BM25 Search
- Vector Search

### Output

```text
search_service.py
```

### Demo

```text
query
↓
top 10 documents
```

---

## Nguyễn Anh Tài

### Tasks
- Query Rewrite
- Synonym Expansion
- Ranking Module

### Output

```text
retrieval_service.py
```

### Demo

```text
query
↓
reranked top results
```

---

## Nguyễn Ngọc Khánh Duy

### Tasks
- Search API
- Context API

### Output

```text
api_server.py
```

### Endpoints

```http
POST /search

POST /context
```

---

# SPRINT 3 - Integration

## Mục tiêu
Ghép toàn bộ pipeline.

---

## Nguyễn Duy Hiếu

### Tasks
- Crawl thêm FAQ
- Crawl CMS Articles
- Crawl Reviews

### Output

```text
expanded_dataset/
```

---

## Đỗ Minh Hiếu

### Tasks
- Chạy cleaning trên dữ liệu thật
- Đo chất lượng dữ liệu

### Output

```text
clean_dataset.parquet

quality_report.md
```

---

## Trương Anh Long

### Tasks
- Áp ontology lên dữ liệu thật
- Gắn metadata

### Output

```text
knowledge_objects.json
```

---

## Vũ Đức Kiên

### Tasks
- Sinh embedding toàn bộ dữ liệu

### Output

```text
embeddings/
```

---

## Lê Hoàng Đạt

### Tasks
- Tạo index Elasticsearch
- Tạo vector index Qdrant

### Output

```text
search_index/
```

---

## Nguyễn Anh Tài

### Tasks
- Hybrid Search
- RRF Fusion
- Re-ranking

### Output

### Demo

```text
query
↓
BM25
+
Vector Search
↓
Fusion
↓
Rerank
↓
Top K
```

---

## Nguyễn Ngọc Khánh Duy

### Tasks
- Tích hợp API
- Logging
- Monitoring

### Output

```text
working_api/
```

### Demo

```http
POST /search
```

Trả về kết quả thật.

---

# SPRINT 4 - Evaluation & Demo

## Mục tiêu
Đánh giá hệ thống và chuẩn bị demo cuối kỳ.

---

## Nguyễn Duy Hiếu

### Report
- Số website crawl
- Số document thu thập

### Output

```text
crawl_report.md
```

---

## Đỗ Minh Hiếu

### Report
- Missing Rate
- Duplicate Rate

### Output

```text
data_quality_report.md
```

---

## Trương Anh Long

### Report
- Metadata Coverage
- Ontology Coverage

### Output

```text
knowledge_report.md
```

---

## Vũ Đức Kiên

### Report
- Chunk Statistics
- Embedding Statistics

### Output

```text
embedding_report.md
```

---

## Lê Hoàng Đạt

### Report
- Search Latency
- Recall@K

### Output

```text
search_report.md
```

---

## Nguyễn Anh Tài

### Report
- MRR
- NDCG
- Retrieval Accuracy

### Output

```text
retrieval_report.md
```

---

## Nguyễn Ngọc Khánh Duy

### Report
- API Latency
- Throughput
- End-to-End Test

### Output

```text
evaluation_report.md

demo_slides.pptx
```

---

# Demo cuối Sprint 4

## Luồng Demo

```text
User Query
↓
Search API
↓
Hybrid Search
↓
Reranking
↓
Knowledge Context
↓
Response
```

### Ví dụ

```text
"Tôi muốn resort yên tĩnh gần biển cho gia đình"
↓
Hệ thống trả:
- Top resorts phù hợp
- Metadata
- Citations
- Context
```

---

# Deliverable cho DA09

Đây sẽ là deliverable cuối cùng của DA10 để DA09 sử dụng.

```text
User Query
↓
Search API
↓
Hybrid Search
↓
Knowledge Context
↓
Response
```