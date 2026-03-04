# Triết-RAG (Retrieval-Augmented Generation)

Dự án này triển khai hệ thống RAG (Phát sinh tăng cường tìm kiếm) cho tài liệu Triết học Việt Nam, sử dụng LangChain, HuggingFace Embeddings và Qdrant Vector Database.

## 🚀 Tính năng chính

- **Xử lý tài liệu thông minh**: Tự động nhận diện cấu trúc (Phần, Chương, Mục) từ PDF.
- **Tiền xử lý & Làm sạch**: Chuẩn hóa khoảng trắng, gộp dòng bị đứt đoạn, bóc tách metadata.
- **Vector Database**: Tích hợp với Qdrant (Cloud/Local) để lưu trữ và tìm kiếm vector hiệu quả.
- **Mô hình Embedding**: Sử dụng `bkai-foundation-models/vietnamese-bi-encoder` cho hiệu năng cao với tiếng Việt.

## 📦 Cấu trúc dự án

Dự án đã được refactor thành một gói (package) `document_processor` để dễ dàng bảo trì và mở rộng:

```text
triet-rag/
├── document_processor/
│   ├── utils.py          # Tiện ích làm sạch văn bản & nhận diện tiêu đề
│   ├── parser.py         # Logic phân tích cấu trúc & phân đoạn văn bản
│   ├── vector_store.py    # Quản lý kết nối Qdrant & Embedding model
│   └── main.py           # Luồng xử lý chính tập hợp các thành phần
└── example.py            # Ví dụ kiểm tra kết quả tìm kiếm
```

## 🛠️ Cài đặt & Sử dụng

### 1. Cài đặt môi trường
Dự án sử dụng `uv` để quản lý package:
```powershell
uv sync
```

### 2. Cấu hình biến môi trường
Tạo file `.env` và thêm các thông tin sau:
```env
QDRANT_MYCLUSTER_ENDPOINT=your_endpoint
QDRANT_MYCLUSTER_API_KEY=your_api_key
```

### 3. Thực thi Pipeline
Chạy luồng xử lý toàn bộ tài liệu và đẩy vào Vector Database:
```powershell
uv run python -m document_processor.main
```

## ⚖️ License
Dự án được phát triển cho mục đích học tập và nghiên cứu.
