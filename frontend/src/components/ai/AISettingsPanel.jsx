import React, { useState, useEffect } from 'react';
import { Settings, Save, RotateCcw, Eye, EyeOff, CheckCircle, XCircle, Loader } from 'lucide-react';
import './AISettingsPanel.css';

// AI 설정 API 서비스
class AISettingsAPI {
  constructor(baseURL = 'http://127.0.0.1:8000') {
    this.baseURL = baseURL;
  }

  async get() {
    const response = await fetch(`${this.baseURL}/api/ai/settings/`);
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }
    return response.json();
  }

  async update(settings) {
    const response = await fetch(`${this.baseURL}/api/ai/settings/`, {
      method: 'PUT',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(settings),
    });
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }
    return response.json();
  }

  async getProviders() {
    const response = await fetch(`${this.baseURL}/api/ai/settings/providers`);
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }
    return response.json();
  }

  async getModels(provider) {
    const response = await fetch(`${this.baseURL}/api/ai/settings/providers/${provider}/models`);
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }
    return response.json();
  }

  async validateApiKey(provider, apiKey) {
    const response = await fetch(`${this.baseURL}/api/ai/settings/validate-api-key`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: new URLSearchParams({ provider, api_key: apiKey }),
    });
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }
    return response.json();
  }

  async reset() {
    const response = await fetch(`${this.baseURL}/api/ai/settings/`, {
      method: 'DELETE',
    });
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }
    return response.json();
  }
}

const AISettingsPanel = ({ onClose, onSettingsChange }) => {
  const [settings, setSettings] = useState({
    provider: 'claude_desktop',
    model: 'claude-desktop',
    api_key: '',
    connection_mode: 'auto',
    timeout: 30,
    max_retries: 3,
    temperature: 0.7,
    max_tokens: 4000,
    mcp_enabled: true,
    mcp_server_url: 'http://localhost:8001',
    show_ai_suggestions: true,
    auto_apply_suggestions: false,
    realtime_collaboration: true
  });

  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [showApiKey, setShowApiKey] = useState(false);
  const [providers, setProviders] = useState([]);
  const [models, setModels] = useState([]);
  const [apiKeyValidation, setApiKeyValidation] = useState({ status: null, message: '' });
  const [connectionStatus, setConnectionStatus] = useState({ connected: false, checking: true });

  const api = new AISettingsAPI();

  useEffect(() => {
    loadSettings();
    loadProviders();
  }, []);

  useEffect(() => {
    if (settings.provider) {
      loadModels(settings.provider);
    }
  }, [settings.provider]);

  const loadSettings = async () => {
    try {
      setLoading(true);
      const data = await api.get();
      setSettings(prev => ({
        ...prev,
        ...data,
        api_key: '' // API 키는 보안상 빈 문자열로 설정
      }));
      checkConnection();
    } catch (error) {
      console.error('설정 로드 실패:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadProviders = async () => {
    try {
      const data = await api.getProviders();
      setProviders(data);
    } catch (error) {
      console.error('제공업체 목록 로드 실패:', error);
    }
  };

  const loadModels = async (provider) => {
    try {
      const data = await api.getModels(provider);
      setModels(data);
      // 현재 모델이 새 제공업체에서 지원되지 않으면 첫 번째 모델로 변경
      if (data.length > 0 && !data.includes(settings.model)) {
        setSettings(prev => ({ ...prev, model: data[0] }));
      }
    } catch (error) {
      console.error('모델 목록 로드 실패:', error);
      setModels([]);
    }
  };

  const checkConnection = () => {
    setConnectionStatus({ connected: true, checking: false });
  };

  const validateApiKey = async (provider, apiKey) => {
    if (!apiKey) {
      setApiKeyValidation({ status: null, message: '' });
      return;
    }

    try {
      setApiKeyValidation({ status: 'checking', message: '검증 중...' });
      const result = await api.validateApiKey(provider, apiKey);
      setApiKeyValidation({
        status: result.valid ? 'valid' : 'invalid',
        message: result.message
      });
    } catch (error) {
      setApiKeyValidation({
        status: 'invalid',
        message: '검증 실패: ' + error.message
      });
    }
  };

  const handleInputChange = (field, value) => {
    setSettings(prev => ({ ...prev, [field]: value }));
    
    // API 키 변경 시 검증
    if (field === 'api_key') {
      const timeoutId = setTimeout(() => {
        validateApiKey(settings.provider, value);
      }, 500);
      return () => clearTimeout(timeoutId);
    }
    
    // 제공업체 변경 시 모델 목록 업데이트
    if (field === 'provider') {
      loadModels(value);
    }
  };

  const handleSave = async () => {
    try {
      setSaving(true);
      const updateData = { ...settings };
      // 빈 API 키는 전송하지 않음
      if (!updateData.api_key) {
        delete updateData.api_key;
      }
      
      const result = await api.update(updateData);
      if (onSettingsChange) {
        onSettingsChange(result);
      }
      alert('설정이 성공적으로 저장되었습니다.');
    } catch (error) {
      console.error('설정 저장 실패:', error);
      alert('설정 저장에 실패했습니다: ' + error.message);
    } finally {
      setSaving(false);
    }
  };

  const handleReset = async () => {
    if (!confirm('모든 설정을 기본값으로 초기화하시겠습니까?')) {
      return;
    }

    try {
      setSaving(true);
      await api.reset();
      await loadSettings();
      alert('설정이 기본값으로 초기화되었습니다.');
    } catch (error) {
      console.error('설정 초기화 실패:', error);
      alert('설정 초기화에 실패했습니다: ' + error.message);
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <div className="ai-settings-panel">
        <div style={{ textAlign: 'center', padding: '40px' }}>
          <Loader className="loading-spinner" style={{ margin: '0 auto 16px' }} />
          <p>설정을 불러오는 중...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="ai-settings-panel">
      <div className="settings-header">
        <h2 className="settings-title">
          <Settings className="settings-icon" />
          AI 설정 관리
        </h2>
        <div className="settings-actions">
          <button className="btn btn-secondary" onClick={onClose}>
            닫기
          </button>
        </div>
      </div>

      {/* 연결 상태 */}
      <div className={`connection-status ${connectionStatus.connected ? 'connected' : 'disconnected'}`}>
        <div className="status-dot"></div>
        <span>
          {connectionStatus.checking ? '연결 확인 중...' :
           connectionStatus.connected ? 'API 서버 연결됨' : 'API 서버 연결 실패'}
        </span>
      </div>

      <form className="settings-form" onSubmit={(e) => e.preventDefault()}>
        {/* 기본 설정 */}
        <div className="settings-section">
          <h3 className="section-title">🤖 AI 제공업체 및 모델</h3>
          
          <div className="form-row">
            <div className="form-group">
              <label className="form-label">AI 제공업체</label>
              <select 
                className="form-select"
                value={settings.provider}
                onChange={(e) => handleInputChange('provider', e.target.value)}
              >
                {providers.map(provider => (
                  <option key={provider} value={provider}>
                    {provider === 'claude_desktop' ? 'Claude Desktop' :
                     provider === 'anthropic' ? 'Anthropic' :
                     provider === 'openai' ? 'OpenAI' :
                     provider === 'local_model' ? '로컬 모델' : provider}
                  </option>
                ))}
              </select>
            </div>
            
            <div className="form-group">
              <label className="form-label">AI 모델</label>
              <select 
                className="form-select"
                value={settings.model}
                onChange={(e) => handleInputChange('model', e.target.value)}
              >
                {models.map(model => (
                  <option key={model} value={model}>{model}</option>
                ))}
              </select>
            </div>
          </div>

          {settings.provider !== 'claude_desktop' && (
            <div className="form-group">
              <label className="form-label">API 키</label>
              <div className="api-key-input-group">
                <input
                  type={showApiKey ? 'text' : 'password'}
                  className="form-input"
                  value={settings.api_key}
                  onChange={(e) => handleInputChange('api_key', e.target.value)}
                  placeholder="API 키를 입력하세요"
                />
                <button
                  type="button"
                  className="api-key-toggle"
                  onClick={() => setShowApiKey(!showApiKey)}
                >
                  {showApiKey ? <EyeOff size={16} /> : <Eye size={16} />}
                </button>
              </div>
              {apiKeyValidation.status && (
                <div className={`validation-status ${apiKeyValidation.status}`}>
                  {apiKeyValidation.status === 'checking' && <Loader size={12} />}
                  {apiKeyValidation.status === 'valid' && <CheckCircle size={12} />}
                  {apiKeyValidation.status === 'invalid' && <XCircle size={12} />}
                  <span>{apiKeyValidation.message}</span>
                </div>
              )}
              <div className="form-help">
                {settings.provider === 'anthropic' && 'sk-ant-로 시작하는 Anthropic API 키'}
                {settings.provider === 'openai' && 'sk-로 시작하는 OpenAI API 키'}
              </div>
            </div>
          )}
        </div>
        {/* 연결 설정 */}
        <div className="settings-section">
          <h3 className="section-title">🌐 연결 설정</h3>
          
          <div className="form-row">
            <div className="form-group">
              <label className="form-label">연결 모드</label>
              <select 
                className="form-select"
                value={settings.connection_mode}
                onChange={(e) => handleInputChange('connection_mode', e.target.value)}
              >
                <option value="auto">자동</option>
                <option value="online">강제 온라인</option>
                <option value="offline">강제 오프라인</option>
              </select>
              <div className="form-help">
                자동: 네트워크 상태에 따라 자동 전환
              </div>
            </div>
            
            <div className="form-group">
              <label className="form-label">타임아웃 (초)</label>
              <input
                type="number"
                className="form-input"
                value={settings.timeout}
                onChange={(e) => handleInputChange('timeout', parseInt(e.target.value))}
                min="5"
                max="300"
              />
            </div>
          </div>

          <div className="form-group">
            <label className="form-label">최대 재시도 횟수</label>
            <input
              type="number"
              className="form-input"
              value={settings.max_retries}
              onChange={(e) => handleInputChange('max_retries', parseInt(e.target.value))}
              min="0"
              max="10"
            />
          </div>

          {settings.provider === 'claude_desktop' && (
            <>
              <div className="form-checkbox">
                <input
                  type="checkbox"
                  id="mcp_enabled"
                  checked={settings.mcp_enabled}
                  onChange={(e) => handleInputChange('mcp_enabled', e.target.checked)}
                />
                <label htmlFor="mcp_enabled">MCP 서버 사용</label>
              </div>
              
              {settings.mcp_enabled && (
                <div className="form-group">
                  <label className="form-label">MCP 서버 URL</label>
                  <input
                    type="text"
                    className="form-input"
                    value={settings.mcp_server_url}
                    onChange={(e) => handleInputChange('mcp_server_url', e.target.value)}
                    placeholder="http://localhost:8001"
                  />
                </div>
              )}
            </>
          )}
        </div>

        {/* AI 모델 설정 */}
        <div className="settings-section">
          <h3 className="section-title">⚙️ 모델 매개변수</h3>
          
          <div className="form-row">
            <div className="form-group">
              <label className="form-label">Temperature ({settings.temperature})</label>
              <input
                type="range"
                className="form-input"
                value={settings.temperature}
                onChange={(e) => handleInputChange('temperature', parseFloat(e.target.value))}
                min="0"
                max="2"
                step="0.1"
              />
              <div className="form-help">
                낮을수록 일관성, 높을수록 창의성
              </div>
            </div>
            
            <div className="form-group">
              <label className="form-label">최대 토큰 수</label>
              <input
                type="number"
                className="form-input"
                value={settings.max_tokens}
                onChange={(e) => handleInputChange('max_tokens', parseInt(e.target.value))}
                min="100"
                max="8000"
              />
            </div>
          </div>
        </div>

        {/* UI 설정 */}
        <div className="settings-section">
          <h3 className="section-title">🎨 사용자 인터페이스</h3>
          
          <div className="form-checkbox">
            <input
              type="checkbox"
              id="show_ai_suggestions"
              checked={settings.show_ai_suggestions}
              onChange={(e) => handleInputChange('show_ai_suggestions', e.target.checked)}
            />
            <label htmlFor="show_ai_suggestions">AI 제안 표시</label>
          </div>
          
          <div className="form-checkbox">
            <input
              type="checkbox"
              id="auto_apply_suggestions"
              checked={settings.auto_apply_suggestions}
              onChange={(e) => handleInputChange('auto_apply_suggestions', e.target.checked)}
            />
            <label htmlFor="auto_apply_suggestions">제안 자동 적용</label>
          </div>
          
          <div className="form-checkbox">
            <input
              type="checkbox"
              id="realtime_collaboration"
              checked={settings.realtime_collaboration}
              onChange={(e) => handleInputChange('realtime_collaboration', e.target.checked)}
            />
            <label htmlFor="realtime_collaboration">실시간 협업</label>
          </div>
        </div>
      </form>

      {/* 하단 버튼 */}
      <div className="settings-footer">
        <div className="footer-info">
          마지막 업데이트: {new Date().toLocaleString()}
        </div>
        <div className="footer-actions">
          <button 
            className="btn btn-danger" 
            onClick={handleReset}
            disabled={saving}
          >
            <RotateCcw size={16} />
            초기화
          </button>
          <button 
            className="btn btn-primary" 
            onClick={handleSave}
            disabled={saving}
          >
            {saving ? <Loader className="loading-spinner" size={16} /> : <Save size={16} />}
            저장
          </button>
        </div>
      </div>
    </div>
  );
};

export default AISettingsPanel;
