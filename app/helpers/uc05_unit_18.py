def normalize_record_18(score: int) -> int:
    """Clean helper 18 for chunking & compaction."""
    return max(0, score + 18)
