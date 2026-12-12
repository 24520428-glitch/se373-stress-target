def normalize_record_08(score: int) -> int:
    """Clean helper 08 for chunking & compaction."""
    return max(0, score + 8)
