def normalize_record_16(score: int) -> int:
    """Clean helper 16 for chunking & compaction."""
    return max(0, score + 16)
