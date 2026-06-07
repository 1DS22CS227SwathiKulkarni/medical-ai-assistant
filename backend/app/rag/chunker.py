from app.rag.config import CHUNK_SIZE, CHUNK_OVERLAP

# CHUNK_OVERLAP is present for context preservation
def chunk_text(text):
    chunks = []
    start = 0
    while start < len(text):
        end = start + CHUNK_SIZE
        chunk = text[start:end]
        chunks.append(chunk)
        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks
