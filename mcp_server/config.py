"""
PlantUMLMCP 설정 관리

MCP 서버의 설정을 관리하는 모듈입니다.
환경변수, 기본값, 런타임 설정을 통합 관리합니다.
"""

import os
import time
import psutil
from datetime import datetime, timezone
from typing import Optional, Dict, Any
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class MCPConfig:
    """
    MCP 서버 설정 클래스
    
    환경변수와 기본값을 통해 서버 설정을 관리합니다.
    """
    
    def __init__(self):
        """설정 초기화"""
        # 서버 기본 정보
        self.server_name = os.getenv("MCP_SERVER_NAME", "PlantUMLMCP")
        self.server_version = os.getenv("MCP_SERVER_VERSION", "2.0.0")
        self.server_description = "PlantUML Model Communication Platform - AI 연동 MCP 서버"
        
        # 네트워크 설정 - STDIO 모드에서는 포트 불필요
        self.host = os.getenv("MCP_HOST", "localhost")
        self.transport = os.getenv("MCP_TRANSPORT", "stdio")  # stdio 또는 tcp
        self.max_connections = int(os.getenv("MCP_MAX_CONNECTIONS", 10))
        self.timeout_seconds = int(os.getenv("MCP_TIMEOUT", 20))  # 타임아웃을 20초로 증가
        
        # 로깅 설정
        self.log_level = os.getenv("MCP_LOG_LEVEL", "INFO").upper()
        self.log_file = os.getenv("MCP_LOG_FILE", None)
        
        # AI 연동 설정
        self.ai_enabled = os.getenv("MCP_AI_ENABLED", "true").lower() == "true"
        self.ai_timeout = int(os.getenv("MCP_AI_TIMEOUT", 30))
        self.ai_max_retries = int(os.getenv("MCP_AI_MAX_RETRIES", 3))
        
        # PlantUML 설정
        self.plantuml_jar_path = os.getenv("PLANTUML_JAR_PATH", None)
        self.plantuml_server_url = os.getenv("PLANTUML_SERVER_URL", None)
        self.max_diagram_size_mb = int(os.getenv("MAX_DIAGRAM_SIZE_MB", 10))
        
        # 파일 시스템 설정
        self.base_directory = Path(os.getenv("MCP_BASE_DIR", Path.cwd()))
        self.temp_directory = Path(os.getenv("MCP_TEMP_DIR", "/tmp/plantumlmcp"))
        self.max_file_size_mb = int(os.getenv("MAX_FILE_SIZE_MB", 50))
        
        # 보안 설정
        self.allow_file_system_access = os.getenv("MCP_ALLOW_FS", "true").lower() == "true"
        self.allowed_extensions = os.getenv("MCP_ALLOWED_EXT", ".puml,.plantuml,.txt,.md").split(",")
        
        # 런타임 상태
        self.start_time = time.time()
        
        # 디렉토리 생성
        self.ensure_directories()
        
        logger.info(f"📋 MCP 설정 초기화 완료: {self.server_name}")
    
    def ensure_directories(self):
        """필요한 디렉토리들을 생성합니다"""
        try:
            self.temp_directory.mkdir(parents=True, exist_ok=True)
            logger.debug(f"📁 임시 디렉토리 확인: {self.temp_directory}")
        except Exception as e:
            logger.warning(f"⚠️ 디렉토리 생성 실패: {e}")
    
    def get_current_timestamp(self) -> str:
        """현재 타임스탬프를 ISO 형식으로 반환"""
        return datetime.now(timezone.utc).isoformat()
    
    def get_uptime(self) -> float:
        """서버 업타임을 초 단위로 반환"""
        return time.time() - self.start_time
    
    def get_uptime_string(self) -> str:
        """서버 업타임을 문자열로 반환"""
        uptime = self.get_uptime()
        hours = int(uptime // 3600)
        minutes = int((uptime % 3600) // 60)
        seconds = int(uptime % 60)
        return f"{hours}h {minutes}m {seconds}s"
    
    def get_memory_usage(self) -> Dict[str, float]:
        """메모리 사용량 정보 반환"""
        try:
            process = psutil.Process()
            memory_info = process.memory_info()
            return {
                "rss_mb": memory_info.rss / 1024 / 1024,  # Resident Set Size
                "vms_mb": memory_info.vms / 1024 / 1024,  # Virtual Memory Size
                "percent": process.memory_percent()
            }
        except Exception as e:
            logger.warning(f"⚠️ 메모리 정보 수집 실패: {e}")
            return {"rss_mb": 0, "vms_mb": 0, "percent": 0}
    
    def to_dict(self) -> Dict[str, Any]:
        """설정을 딕셔너리로 변환"""
        return {
            "server": {
                "name": self.server_name,
                "version": self.server_version,
                "description": self.server_description,
                "uptime": self.get_uptime_string()
            },
            "network": {
                "host": self.host,
                "transport": self.transport,
                "max_connections": self.max_connections,
                "timeout_seconds": self.timeout_seconds
            },
            "logging": {
                "level": self.log_level,
                "file": self.log_file
            },
            "ai": {
                "enabled": self.ai_enabled,
                "timeout": self.ai_timeout,
                "max_retries": self.ai_max_retries
            },
            "plantuml": {
                "jar_path": self.plantuml_jar_path,
                "server_url": self.plantuml_server_url,
                "max_diagram_size_mb": self.max_diagram_size_mb
            },
            "filesystem": {
                "base_directory": str(self.base_directory),
                "temp_directory": str(self.temp_directory),
                "max_file_size_mb": self.max_file_size_mb,
                "allow_file_system_access": self.allow_file_system_access,
                "allowed_extensions": self.allowed_extensions
            }
        }
    
    def validate(self) -> bool:
        """설정 유효성 검증"""
        try:
            # 포트 범위 검증 (TCP 모드에서만 필요)
            if self.transport == "tcp" and hasattr(self, 'port'):
                if not (1 <= self.port <= 65535):
                    logger.error(f"❌ 잘못된 포트 번호: {self.port}")
                    return False
            
            # 디렉토리 접근 권한 검증
            if not self.base_directory.exists():
                logger.error(f"❌ 기본 디렉토리가 존재하지 않음: {self.base_directory}")
                return False
            
            # 로그 레벨 검증
            valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
            if self.log_level not in valid_levels:
                logger.warning(f"⚠️ 알 수 없는 로그 레벨: {self.log_level}, INFO로 설정")
                self.log_level = "INFO"
            
            logger.info("✅ 설정 유효성 검증 완료")
            return True
            
        except Exception as e:
            logger.error(f"❌ 설정 검증 실패: {e}")
            return False
    
    def __repr__(self) -> str:
        """설정 정보 문자열 표현"""
        transport_info = f"transport={self.transport}"
        if hasattr(self, 'port') and self.transport == "tcp":
            transport_info = f"{self.host}:{self.port}"
        return f"MCPConfig(server={self.server_name}:{transport_info}, ai_enabled={self.ai_enabled})"
