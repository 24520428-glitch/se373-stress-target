def normalize_record_13(score: int) -> int:
    """Clean helper 13 for chunking & compaction."""
    return max(0, score + 13)
