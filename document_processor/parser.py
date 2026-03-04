from .utils import detect_heading_level, reset_lower_levels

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
