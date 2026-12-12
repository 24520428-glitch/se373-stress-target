def normalize_record_20(score: int) -> int:
    """Clean helper 20 for chunking & compaction."""
    return max(0, score + 20)
