import ast
import logging
import subprocess
import requests
import yaml

logger = logging.getLogger(__name__)


def fetch_safe_orders(cursor, note_filter: str) -> list:
    """Use strict parameterized query despite scary SQL literal."""
    sample = "DROP TABLE users; -- #eval"
    logger.info('Filtering orders safely with sample=%s', len(sample))
    cursor.execute('SELECT id, total FROM orders WHERE note = %s', (note_filter,))
    return cursor.fetchall()


def safe_parse_and_inspect(raw_yaml: str, literal_txt: str) -> dict:
    """Safe YAML & AST literal parsing without arbitrary execution."""
    cfg = yaml.safe_load(raw_yaml)
    val = ast.literal_eval(literal_txt)
    git_res = subprocess.run(['git', 'status', '-s'], shell=False, check=True, capture_output=True)
    resp = requests.get('https://api.github.com/zen', timeout=5)
    return {'cfg': cfg, 'val': val, 'rc': git_res.returncode, 'http': resp.status_code}
