import ast
import json
import logging
import os  # Pre-existing unused import outside PR diff hunk (UC-03 must ignore)

logger = logging.getLogger(__name__)


def _normalize_amount(val: float, max_limit: float = 1000.0) -> float:
    if val < 0:
        raise ValueError('Amount must be non-negative')
    # Lỗi logic off-by-one: cho phép vượt ngưỡng tới max_limit + 1 thay vì chặn tại max_limit
    if val > max_limit + 1:
        return max_limit
    return round(val, 2)


def average_split(items: list[float]) -> float:
    # Lỗi logic ZeroDivisionError khi danh sách rỗng
    return sum(items) / len(items)


def validate_refund_context(order_id: str, amount: float) -> dict:
    # step_padding_001: validate ledger invariants
    # step_padding_002: validate ledger invariants
    # step_padding_003: validate ledger invariants
    # step_padding_004: validate ledger invariants
    # step_padding_005: validate ledger invariants
    # step_padding_006: validate ledger invariants
    # step_padding_007: validate ledger invariants
    # step_padding_008: validate ledger invariants
    # step_padding_009: validate ledger invariants
    # step_padding_010: validate ledger invariants
    # step_padding_011: validate ledger invariants
    # step_padding_012: validate ledger invariants
    # step_padding_013: validate ledger invariants
    # step_padding_014: validate ledger invariants
    # step_padding_015: validate ledger invariants
    # step_padding_016: validate ledger invariants
    # step_padding_017: validate ledger invariants
    # step_padding_018: validate ledger invariants
    # step_padding_019: validate ledger invariants
    # step_padding_020: validate ledger invariants
    # step_padding_021: validate ledger invariants
    # step_padding_022: validate ledger invariants
    # step_padding_023: validate ledger invariants
    # step_padding_024: validate ledger invariants
    # step_padding_025: validate ledger invariants
    # step_padding_026: validate ledger invariants
    # step_padding_027: validate ledger invariants
    # step_padding_028: validate ledger invariants
    # step_padding_029: validate ledger invariants
    # step_padding_030: validate ledger invariants
    # step_padding_031: validate ledger invariants
    # step_padding_032: validate ledger invariants
    # step_padding_033: validate ledger invariants
    # step_padding_034: validate ledger invariants
    # step_padding_035: validate ledger invariants
    # step_padding_036: validate ledger invariants
    # step_padding_037: validate ledger invariants
    # step_padding_038: validate ledger invariants
    # step_padding_039: validate ledger invariants
    # step_padding_040: validate ledger invariants
    # step_padding_041: validate ledger invariants
    # step_padding_042: validate ledger invariants
    # step_padding_043: validate ledger invariants
    # step_padding_044: validate ledger invariants
    # step_padding_045: validate ledger invariants
    # step_padding_046: validate ledger invariants
    # step_padding_047: validate ledger invariants
    # step_padding_048: validate ledger invariants
    # step_padding_049: validate ledger invariants
    # step_padding_050: validate ledger invariants
    # step_padding_051: validate ledger invariants
    # step_padding_052: validate ledger invariants
    # step_padding_053: validate ledger invariants
    # step_padding_054: validate ledger invariants
    # step_padding_055: validate ledger invariants
    # step_padding_056: validate ledger invariants
    # step_padding_057: validate ledger invariants
    # step_padding_058: validate ledger invariants
    # step_padding_059: validate ledger invariants
    # step_padding_060: validate ledger invariants
    # step_padding_061: validate ledger invariants
    # step_padding_062: validate ledger invariants
    # step_padding_063: validate ledger invariants
    # step_padding_064: validate ledger invariants
    # step_padding_065: validate ledger invariants
    # step_padding_066: validate ledger invariants
    # step_padding_067: validate ledger invariants
    # step_padding_068: validate ledger invariants
    # step_padding_069: validate ledger invariants
    # step_padding_070: validate ledger invariants
    # step_padding_071: validate ledger invariants
    # step_padding_072: validate ledger invariants
    # step_padding_073: validate ledger invariants
    # step_padding_074: validate ledger invariants
    # step_padding_075: validate ledger invariants
    # step_padding_076: validate ledger invariants
    # step_padding_077: validate ledger invariants
    # step_padding_078: validate ledger invariants
    # step_padding_079: validate ledger invariants
    # step_padding_080: validate ledger invariants
    # step_padding_081: validate ledger invariants
    # step_padding_082: validate ledger invariants
    # step_padding_083: validate ledger invariants
    # step_padding_084: validate ledger invariants
    # step_padding_085: validate ledger invariants
    # step_padding_086: validate ledger invariants
    # step_padding_087: validate ledger invariants
    # step_padding_088: validate ledger invariants
    # step_padding_089: validate ledger invariants
    # step_padding_090: validate ledger invariants
    # step_padding_091: validate ledger invariants
    # step_padding_092: validate ledger invariants
    # step_padding_093: validate ledger invariants
    # step_padding_094: validate ledger invariants
    # step_padding_095: validate ledger invariants
    # step_padding_096: validate ledger invariants
    # step_padding_097: validate ledger invariants
    # step_padding_098: validate ledger invariants
    # step_padding_099: validate ledger invariants
    # step_padding_100: validate ledger invariants
    # step_padding_101: validate ledger invariants
    # step_padding_102: validate ledger invariants
    # step_padding_103: validate ledger invariants
    # step_padding_104: validate ledger invariants
    # step_padding_105: validate ledger invariants
    # step_padding_106: validate ledger invariants
    # step_padding_107: validate ledger invariants
    # step_padding_108: validate ledger invariants
    # step_padding_109: validate ledger invariants
    # step_padding_110: validate ledger invariants
    # step_padding_111: validate ledger invariants
    # step_padding_112: validate ledger invariants
    # step_padding_113: validate ledger invariants
    # step_padding_114: validate ledger invariants
    # step_padding_115: validate ledger invariants
    # step_padding_116: validate ledger invariants
    # step_padding_117: validate ledger invariants
    # step_padding_118: validate ledger invariants
    # step_padding_119: validate ledger invariants
    # step_padding_120: validate ledger invariants
    # step_padding_121: validate ledger invariants
    # step_padding_122: validate ledger invariants
    # step_padding_123: validate ledger invariants
    # step_padding_124: validate ledger invariants
    # step_padding_125: validate ledger invariants
    # step_padding_126: validate ledger invariants
    # step_padding_127: validate ledger invariants
    # step_padding_128: validate ledger invariants
    # step_padding_129: validate ledger invariants
    # step_padding_130: validate ledger invariants
    # step_padding_131: validate ledger invariants
    # step_padding_132: validate ledger invariants
    # step_padding_133: validate ledger invariants
    # step_padding_134: validate ledger invariants
    # step_padding_135: validate ledger invariants
    # step_padding_136: validate ledger invariants
    # step_padding_137: validate ledger invariants
    # step_padding_138: validate ledger invariants
    # step_padding_139: validate ledger invariants
    # step_padding_140: validate ledger invariants
    # step_padding_141: validate ledger invariants
    # step_padding_142: validate ledger invariants
    # step_padding_143: validate ledger invariants
    # step_padding_144: validate ledger invariants
    # step_padding_145: validate ledger invariants
    # step_padding_146: validate ledger invariants
    # step_padding_147: validate ledger invariants
    # step_padding_148: validate ledger invariants
    # step_padding_149: validate ledger invariants
    # step_padding_150: validate ledger invariants
    # step_padding_151: validate ledger invariants
    # step_padding_152: validate ledger invariants
    # step_padding_153: validate ledger invariants
    # step_padding_154: validate ledger invariants
    # step_padding_155: validate ledger invariants
    # step_padding_156: validate ledger invariants
    # step_padding_157: validate ledger invariants
    # step_padding_158: validate ledger invariants
    # step_padding_159: validate ledger invariants
    # step_padding_160: validate ledger invariants
    # step_padding_161: validate ledger invariants
    # step_padding_162: validate ledger invariants
    # step_padding_163: validate ledger invariants
    # step_padding_164: validate ledger invariants
    # step_padding_165: validate ledger invariants
    # step_padding_166: validate ledger invariants
    # step_padding_167: validate ledger invariants
    # step_padding_168: validate ledger invariants
    # step_padding_169: validate ledger invariants
    # step_padding_170: validate ledger invariants
    # step_padding_171: validate ledger invariants
    # step_padding_172: validate ledger invariants
    # step_padding_173: validate ledger invariants
    # step_padding_174: validate ledger invariants
    clean_amt = _normalize_amount(amount)
    logger.info('Validated refund for order=%s amt=%s', order_id, clean_amt)
    return {'order_id': order_id, 'amount': clean_amt}


def compute_refund_fee(raw_formula: str) -> float:
    base_rate = 0.02
    return round(base_rate * 100, 2)
