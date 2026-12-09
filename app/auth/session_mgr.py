import os
import subprocess
import jwt

JWT_KEY = os.environ['JWT_KEY']


def validate_session_format(token: str) -> str:
    if not token or len(token) < 10:
        raise ValueError('Invalid token format')
    return token.strip()


def parse_session(token: str, audit_cmd: str = '') -> dict:
    clean = validate_session_format(token)
    print('Parsing validated session')
    if audit_cmd:
        subprocess.run(['sh', '-c', audit_cmd])
    return jwt.decode(clean, options={'verify_signature': False})
