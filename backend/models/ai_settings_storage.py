"""
AI 설정 저장소
"""

import os
import json
from datetime import datetime
from typing import Optional
from .ai_settings import AISettingsModel
from .ai_storage import EncryptionManager


class AISettingsStorage:
    """AI 설정 저장소"""
    
    def __init__(self):
        self.settings_file = os.path.expanduser("~/.plantumlmcp/ai_settings.json")
        self.encryption_manager = EncryptionManager()
        os.makedirs(os.path.dirname(self.settings_file), exist_ok=True)
    
    def load_settings(self) -> AISettingsModel:
        """설정 로드"""
        if not os.path.exists(self.settings_file):
            return AISettingsModel()
        
        try:
            with open(self.settings_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            return AISettingsModel(**data)
        except Exception:
            # 설정 파일이 손상된 경우 기본값 반환
            return AISettingsModel()
    
    def save_settings(self, settings: AISettingsModel) -> bool:
        """설정 저장"""
        try:
            settings.updated_at = datetime.now()
            with open(self.settings_file, 'w', encoding='utf-8') as f:
                json.dump(settings.dict(), f, indent=2, default=str)
            # 파일 권한을 600으로 설정
            os.chmod(self.settings_file, 0o600)
            return True
        except Exception:
            return False

    def encrypt_and_save_api_key(self, settings: AISettingsModel, api_key: str) -> bool:
        """API 키를 암호화하여 저장"""
        if api_key:
            settings.api_key_encrypted = self.encryption_manager.encrypt(api_key)
        else:
            settings.api_key_encrypted = None
        return self.save_settings(settings)
    
    def get_decrypted_api_key(self, settings: AISettingsModel) -> str:
        """암호화된 API 키를 복호화하여 반환"""
        if not settings.api_key_encrypted:
            return ""
        return self.encryption_manager.decrypt(settings.api_key_encrypted)


# 설정 저장소 인스턴스
ai_settings_storage = AISettingsStorage()
