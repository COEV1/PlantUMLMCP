"""
PlantUMLMCP 유틸리티 함수들

로깅, 파일 처리, 네트워크 등 공통 유틸리티 기능을 제공합니다.
"""

import logging
import sys
import json
import hashlib
from datetime import datetime
from typing import Any, Dict, Optional, Union
from pathlib import Path
import traceback


def setup_logging(level: str = "INFO", log_file: Optional[str] = None):
    """
    로깅 시스템 설정 (MCP STDIO 모드용 - 파일로만 출력)
    
    Args:
        level: 로그 레벨 (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: 로그 파일 경로 (None인 경우 임시 파일 사용)
    """
    # 로그 레벨 설정
    log_level = getattr(logging, level.upper(), logging.INFO)
    
    # 로그 포매터 설정
    formatter = logging.Formatter(
        fmt='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # 핸들러 설정
    handlers = []
    
    # 파일 핸들러 (필수)
    if not log_file:
        log_file = "mcp_server.log"  # 기본 로그 파일
    
    try:
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setFormatter(formatter)
        handlers.append(file_handler)
    except Exception as e:
        # 파일 핸들러 실패시에도 stderr 사용하지 않음
        pass
    
    # 루트 로거 설정 (콘솔 핸들러 제거)
    logging.basicConfig(
        level=log_level,
        handlers=handlers,
        force=True
    )
    
    # 모든 외부 라이브러리 로그 완전 억제
    logging.getLogger("uvicorn").setLevel(logging.CRITICAL)
    logging.getLogger("fastapi").setLevel(logging.CRITICAL)
    logging.getLogger("httpx").setLevel(logging.CRITICAL)
    logging.getLogger("FastMCP").setLevel(logging.CRITICAL)
    logging.getLogger("mcp").setLevel(logging.CRITICAL)
    logging.getLogger().setLevel(logging.CRITICAL)
    
    # Rich 및 기타 콘솔 출력 라이브러리 억제
    try:
        import rich.console
        rich.console.Console._stderr = open('/dev/null', 'w')
        rich.console.Console._stdout = open('/dev/null', 'w')
    except:
        pass


def safe_json_loads(data: str, default: Any = None) -> Any:
    """
    안전한 JSON 파싱
    
    Args:
        data: JSON 문자열
        default: 파싱 실패 시 반환값
    
    Returns:
        파싱된 객체 또는 기본값
    """
    try:
        return json.loads(data)
    except (json.JSONDecodeError, TypeError) as e:
        logging.warning(f"JSON 파싱 실패: {e}")
        return default


def safe_json_dumps(obj: Any, default: str = "{}") -> str:
    """
    안전한 JSON 직렬화
    
    Args:
        obj: 직렬화할 객체
        default: 직렬화 실패 시 반환값
    
    Returns:
        JSON 문자열 또는 기본값
    """
    try:
        return json.dumps(obj, ensure_ascii=False, indent=2)
    except (TypeError, ValueError) as e:
        logging.warning(f"JSON 직렬화 실패: {e}")
        return default


def generate_hash(data: Union[str, bytes], algorithm: str = "sha256") -> str:
    """
    데이터 해시 생성
    
    Args:
        data: 해시할 데이터
        algorithm: 해시 알고리즘 (md5, sha1, sha256 등)
    
    Returns:
        헥스 해시 문자열
    """
    if isinstance(data, str):
        data = data.encode('utf-8')
    
    hash_obj = hashlib.new(algorithm)
    hash_obj.update(data)
    return hash_obj.hexdigest()


def format_error(error: Exception, include_traceback: bool = False) -> Dict[str, str]:
    """
    에러 정보를 딕셔너리로 포매팅
    
    Args:
        error: 예외 객체
        include_traceback: 트레이스백 포함 여부
    
    Returns:
        에러 정보 딕셔너리
    """
    result = {
        "error_type": type(error).__name__,
        "error_message": str(error),
        "timestamp": datetime.now().isoformat()
    }
    
    if include_traceback:
        result["traceback"] = traceback.format_exc()
    
    return result


def validate_file_path(file_path: Union[str, Path], allowed_extensions: list = None) -> bool:
    """
    파일 경로 유효성 검증
    
    Args:
        file_path: 검증할 파일 경로
        allowed_extensions: 허용된 확장자 목록
    
    Returns:
        유효 여부
    """
    try:
        path = Path(file_path)
        
        # 파일 존재 확인
        if not path.exists():
            return False
        
        # 확장자 검증
        if allowed_extensions:
            if path.suffix.lower() not in [ext.lower() for ext in allowed_extensions]:
                return False
        
        # 디렉토리 트래버설 공격 방지
        resolved_path = path.resolve()
        if ".." in str(resolved_path):
            return False
        
        return True
        
    except Exception:
        return False


def sanitize_filename(filename: str) -> str:
    """
    파일명 안전화
    
    Args:
        filename: 원본 파일명
    
    Returns:
        안전한 파일명
    """
    # 위험한 문자 제거
    unsafe_chars = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']
    safe_filename = filename
    
    for char in unsafe_chars:
        safe_filename = safe_filename.replace(char, '_')
    
    # 길이 제한
    if len(safe_filename) > 255:
        name, ext = Path(safe_filename).stem, Path(safe_filename).suffix
        safe_filename = name[:255-len(ext)] + ext
    
    return safe_filename.strip()


def get_file_info(file_path: Union[str, Path]) -> Dict[str, Any]:
    """
    파일 정보 수집
    
    Args:
        file_path: 파일 경로
    
    Returns:
        파일 정보 딕셔너리
    """
    try:
        path = Path(file_path)
        
        if not path.exists():
            return {"exists": False}
        
        stat = path.stat()
        
        return {
            "exists": True,
            "name": path.name,
            "size_bytes": stat.st_size,
            "size_mb": round(stat.st_size / 1024 / 1024, 2),
            "extension": path.suffix,
            "is_file": path.is_file(),
            "is_dir": path.is_dir(),
            "created": datetime.fromtimestamp(stat.st_ctime).isoformat(),
            "modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
            "hash": generate_hash(path.read_bytes()) if path.is_file() and stat.st_size < 10*1024*1024 else None
        }
        
    except Exception as e:
        return {
            "exists": False,
            "error": str(e)
        }
