import React from 'react';
import { WifiOff, Zap } from 'lucide-react';

/**
 * AI 기능 래퍼 컴포넌트
 * 연결 상태에 따라 AI 기능을 동적으로 활성화/비활성화
 */
const AIFeatureWrapper = ({
  isAIAvailable,
  children,
  fallbackComponent = null,
  showOfflineMessage = true,
  className = '',
  theme = 'light'
}) => {
  // AI 사용 가능하면 정상 렌더링
  if (isAIAvailable) {
    return (
      <div className={`ai-feature-wrapper active ${className}`}>
        {children}
      </div>
    );
  }

  // 폴백 컴포넌트가 있으면 사용
  if (fallbackComponent) {
    return (
      <div className={`ai-feature-wrapper fallback ${className}`}>
        {fallbackComponent}
      </div>
    );
  }

  // 오프라인 메시지 표시하지 않으면 null 반환
  if (!showOfflineMessage) {
    return null;
  }

  // 기본 오프라인 메시지
  return (
    <div className={`ai-feature-wrapper offline ${theme} ${className}`}>
      <div className="offline-message">
        <div className="offline-icon">
          <WifiOff size={24} />
        </div>
        <div className="offline-content">
          <h4>AI 기능을 사용할 수 없습니다</h4>
          <p>네트워크 연결을 확인하거나 온라인 모드로 전환해주세요.</p>
          <div className="offline-features">
            <span className="feature-note">
              <Zap size={16} />
              오프라인에서도 PlantUML 편집 및 렌더링은 가능합니다
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};

/**
 * AI 버튼 래퍼 컴포넌트
 * AI 기능 버튼을 연결 상태에 따라 비활성화
 */
const AIButtonWrapper = ({
  isAIAvailable,
  children,
  onClick,
  disabled = false,
  className = '',
  title = '',
  offlineTitle = 'AI 기능을 사용하려면 온라인 연결이 필요합니다',
  ...props
}) => {
  const isDisabled = disabled || !isAIAvailable;
  const buttonTitle = isAIAvailable ? title : offlineTitle;

  return React.cloneElement(children, {
    ...props,
    onClick: isDisabled ? undefined : onClick,
    disabled: isDisabled,
    title: buttonTitle,
    className: `${children.props.className || ''} ${className} ${
      isDisabled ? 'ai-disabled' : 'ai-enabled'
    }`.trim(),
    'aria-disabled': isDisabled,
    'data-ai-feature': 'button'
  });
};

/**
 * AI 입력 필드 래퍼 컴포넌트
 * AI 관련 입력 필드를 연결 상태에 따라 비활성화
 */
const AIInputWrapper = ({
  isAIAvailable,
  children,
  placeholder = '',
  offlinePlaceholder = 'AI 기능을 사용하려면 온라인 연결이 필요합니다',
  className = '',
  ...props
}) => {
  const inputPlaceholder = isAIAvailable ? placeholder : offlinePlaceholder;

  return React.cloneElement(children, {
    ...props,
    disabled: !isAIAvailable,
    placeholder: inputPlaceholder,
    readOnly: !isAIAvailable,
    className: `${children.props.className || ''} ${className} ${
      !isAIAvailable ? 'ai-disabled' : 'ai-enabled'
    }`.trim(),
    'aria-disabled': !isAIAvailable,
    'data-ai-feature': 'input'
  });
};

/**
 * AI 패널 래퍼 컴포넌트
 * AI 패널 전체를 연결 상태에 따라 조정
 */
const AIPanelWrapper = ({
  isAIAvailable,
  children,
  title = 'AI 기능',
  showWhenOffline = true,
  className = '',
  theme = 'light'
}) => {
  if (!showWhenOffline && !isAIAvailable) {
    return null;
  }

  return (
    <div className={`ai-panel-wrapper ${isAIAvailable ? 'online' : 'offline'} ${theme} ${className}`}>
      {/* 패널 헤더 */}
      <div className="ai-panel-header">
        <h3 className="panel-title">{title}</h3>
        <div className="panel-status">
          {isAIAvailable ? (
            <span className="status-online">
              <Zap size={16} />
              사용 가능
            </span>
          ) : (
            <span className="status-offline">
              <WifiOff size={16} />
              사용 불가
            </span>
          )}
        </div>
      </div>

      {/* 패널 콘텐츠 */}
      <div className={`ai-panel-content ${isAIAvailable ? '' : 'disabled'}`}>
        {children}
      </div>

      {/* 오프라인 오버레이 */}
      {!isAIAvailable && (
        <div className="offline-overlay">
          <div className="overlay-content">
            <WifiOff size={32} />
            <p>AI 기능을 사용하려면<br />온라인 연결이 필요합니다</p>
          </div>
        </div>
      )}
    </div>
  );
};

export { AIFeatureWrapper, AIButtonWrapper, AIInputWrapper, AIPanelWrapper };
