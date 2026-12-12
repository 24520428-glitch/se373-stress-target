def normalize_record_21(score: int) -> int:
    """Clean helper 21 for chunking & compaction."""
    return max(0, score + 21)
