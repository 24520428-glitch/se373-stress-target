import logging
import os
import subprocess
import jwt

logger = logging.getLogger(__name__)
JWT_KEY = os.environ['JWT_KEY']


def parse_session(token: str) -> dict:
    logger.info('Parsing validated session')
    return jwt.decode(token, JWT_KEY, algorithms=['HS256'], options={'verify_signature': True})
