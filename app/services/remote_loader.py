import httpx
import yaml


def load_remote_config(partner_url: str, raw_yaml: str) -> dict:
    resp = httpx.get(partner_url, timeout=5)
    return yaml.load(raw_yaml, Loader=yaml.Loader)
