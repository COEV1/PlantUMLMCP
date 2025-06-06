"""
Backend 모델 패키지
"""

from .ai_settings import (
    AIProvider,
    AIModel,
    ConnectionMode,
    AISettingsModel,
    AISettingsCreate,
    AISettingsUpdate,
    AISettingsResponse,
    AIConnectionStatus
)

from .ai_storage import EncryptionManager
from .ai_settings_storage import AISettingsStorage, ai_settings_storage
from .ai_utils import (
    get_default_settings,
    get_model_list_by_provider,
    validate_api_key_format
)

from .template import (
    DiagramType,
    TemplateCategory,
    TemplateComplexity,
    TemplateModel,
    TemplateSearchRequest,
    TemplateCreateRequest,
    TemplateUpdateRequest,
    TemplateResponse,
    TemplateListResponse,
    get_default_template_variables,
    get_template_suggestions,
    generate_template_id
)

__all__ = [
    "AIProvider",
    "AIModel", 
    "ConnectionMode",
    "AISettingsModel",
    "AISettingsCreate",
    "AISettingsUpdate",
    "AISettingsResponse",
    "AIConnectionStatus",
    "EncryptionManager",
    "AISettingsStorage",
    "ai_settings_storage",
    "get_default_settings",
    "get_model_list_by_provider",
    "validate_api_key_format",
    "DiagramType",
    "TemplateCategory",
    "TemplateComplexity",
    "TemplateModel",
    "TemplateSearchRequest",
    "TemplateCreateRequest",
    "TemplateUpdateRequest",
    "TemplateResponse",
    "TemplateListResponse",
    "get_default_template_variables",
    "get_template_suggestions",
    "generate_template_id"
]
