import React from 'react';
import { Monitor, Sun, Moon, Wifi, WifiOff, AlertTriangle, CheckCircle, Activity } from 'lucide-react';

const Header = ({ 
  theme, 
  onThemeToggle, 
  isOnline, 
  currentFile, 
  isDirty, 
  validationErrors = [],
  onToggleAPITest 
}) => {
  const errorCount = validationErrors.filter(e => e.severity === 'error').length;
  const warningCount = validationErrors.filter(e => e.severity === 'warning').length;

  return (
    <header className="header">
      <div className="header-left">
        <div className="logo">
          <Monitor size={24} />
          <span>PlantUMLMCP</span>
        </div>
        
        <div className="file-info">
          {currentFile && (
            <span className="current-file">
              {currentFile.name}
              {isDirty && <span className="dirty-indicator">•</span>}
            </span>
          )}
        </div>
        
        <div className="validation-summary">
          {errorCount > 0 && (
            <div className="validation-count error">
              <AlertTriangle size={16} />
              <span>{errorCount}</span>
            </div>
          )}
          {warningCount > 0 && (
            <div className="validation-count warning">
              <AlertTriangle size={16} />
              <span>{warningCount}</span>
            </div>
          )}
          {validationErrors.length === 0 && (
            <div className="validation-count success">
              <CheckCircle size={16} />
              <span>정상</span>
            </div>
          )}
        </div>
        
        <div className="connection-status">
          {isOnline ? (
            <div className="status online">
              <Wifi size={16} />
              <span>Online</span>
            </div>
          ) : (
            <div className="status offline">
              <WifiOff size={16} />
              <span>Offline</span>
            </div>
          )}
        </div>
      </div>
      
      <div className="header-right">
        <button 
          className="api-test-button"
          onClick={onToggleAPITest}
          aria-label="API 연동 테스트"
          title="API 연동 상태 확인"
        >
          <Activity size={20} />
        </button>
        
        <button 
          className="theme-toggle"
          onClick={onThemeToggle}
          aria-label="테마 변경"
          title={`${theme === 'light' ? '다크' : '라이트'} 테마로 변경`}
        >
          {theme === 'light' ? <Moon size={20} /> : <Sun size={20} />}
        </button>
      </div>
    </header>
  );
};

export default Header;