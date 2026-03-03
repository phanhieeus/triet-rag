from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
import re

file_path = r"C:\Users\phann\workspace\Products\New folder\pdf_files\triet.pdf"

loader = PyPDFLoader(file_path)
raw_docs = loader.load()


# =============================
# CLEANING
# =============================

def normalize_whitespace(text):
    text = re.sub(r'\r', '\n', text)
    text = re.sub(r'\n+', '\n', text)
    text = re.sub(r'[ \t]+', ' ', text)
    return text.strip()


def detect_heading_level(line):
    if re.match(r"^Phần\s+[IVXLCDM]+", line):
        return "part"
    elif re.match(r"^Chương\s+[IVXLCDM]+", line):
        return "chapter"
    elif re.match(r"^[IVXLCDM]+\-\s", line):
        return "section"
    elif re.match(r"^\d+\.", line):
        return "subsection"
    elif re.match(r"^[a-z]\)", line):
        return "subsubsection"
    else:
        return None


def merge_broken_lines(text):
    lines = text.split("\n")
    if not lines:
        return text

    merged = []
    buffer = lines[0]

    for line in lines[1:]:
        if (
            not buffer.endswith(('.', ':', ';', '?', '!'))
            and not detect_heading_level(line)
        ):
            buffer += " " + line
        else:
            merged.append(buffer)
            buffer = line

    merged.append(buffer)
    return "\n".join(merged)


# =============================
# PARSE STRUCTURE (STATE MACHINE)
# =============================

def reset_lower_levels(meta, level):
    hierarchy = ["part", "chapter", "section", "subsection", "subsubsection"]
    index = hierarchy.index(level)

    for lower_level in hierarchy[index + 1:]:
        meta[lower_level] = None


def parse_structure(text, page_number):
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    current_meta = {
        "part": None,
        "chapter": None,
        "section": None,
        "subsection": None,
        "subsubsection": None,
        "page": page_number
    }

    blocks = []
    current_content = ""

    for line in lines:

        level = detect_heading_level(line)

        if level:
            # Flush block nếu đang có content
            if current_content.strip():
                blocks.append(
                    (
                        current_meta.copy(),
                        current_content.strip()
                    )
                )
                current_content = ""

            # Update metadata
            current_meta[level] = line
            reset_lower_levels(current_meta, level)

            # (QUAN TRỌNG) Inject heading vào nội dung block mới
            current_content = line + "\n"

        else:
            current_content += line + "\n"

    # Flush cuối
    if current_content.strip():
        blocks.append(
            (
                current_meta.copy(),
                current_content.strip()
            )
        )

    return blocks


# =============================
# BUILD DOCUMENTS
# =============================

structured_docs = []

for doc in raw_docs:
    text = normalize_whitespace(doc.page_content)
    text = merge_broken_lines(text)

    blocks = parse_structure(text, doc.metadata.get("page", 0))

    for metadata, content in blocks:
        structured_docs.append(
            Document(
                page_content=content,
                metadata=metadata
            )
        )

from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer(  
    "bkai-foundation-models/vietnamese-bi-encoder"
)

texts = [doc.page_content for doc in structured_docs]

vectors = embedding_model.encode(
    texts,
    normalize_embeddings=True,
    batch_size=32,
    show_progress_bar=True
)


# =============================
# TEST
# =============================

print(len(structured_docs))
print(vectors.shape)