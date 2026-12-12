def normalize_record_09(score: int) -> int:
    """Clean helper 09 for chunking & compaction."""
    return max(0, score + 9)
