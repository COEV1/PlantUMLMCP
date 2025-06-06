"""
API 키 암호화 관리자
"""

import os
import base64
from cryptography.fernet import Fernet


class EncryptionManager:
    """API 키 암호화 관리자"""
    
    def __init__(self):
        self._key = self._get_or_create_key()
        self._cipher = Fernet(self._key)
    
    def _get_or_create_key(self) -> bytes:
        """암호화 키 생성 또는 로드"""
        key_file = os.path.expanduser("~/.plantumlmcp/encryption.key")
        os.makedirs(os.path.dirname(key_file), exist_ok=True)
        
        if os.path.exists(key_file):
            with open(key_file, 'rb') as f:
                return f.read()
        else:
            key = Fernet.generate_key()
            with open(key_file, 'wb') as f:
                f.write(key)
            # 파일 권한을 600으로 설정 (소유자만 읽기/쓰기)
            os.chmod(key_file, 0o600)
            return key
    
    def encrypt(self, plaintext: str) -> str:
        """평문을 암호화"""
        if not plaintext:
            return ""
        encrypted = self._cipher.encrypt(plaintext.encode())
        return base64.b64encode(encrypted).decode()
    
    def decrypt(self, ciphertext: str) -> str:
        """암호문을 복호화"""
        if not ciphertext:
            return ""
        try:
            encrypted = base64.b64decode(ciphertext.encode())
            decrypted = self._cipher.decrypt(encrypted)
            return decrypted.decode()
        except Exception:
            return ""
