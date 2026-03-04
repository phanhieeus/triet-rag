import re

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

def reset_lower_levels(meta, level):
    hierarchy = ["part", "chapter", "section", "subsection", "subsubsection"]
    index = hierarchy.index(level)

    for lower_level in hierarchy[index + 1:]:
        meta[lower_level] = None
