import React, { useState } from 'react';
import { Download, X, FileImage, FileText, File, Loader, Settings } from 'lucide-react';
import { EXPORT_FORMATS, useEnhancedDiagramExporter } from '../hooks/useEnhancedDiagramExporter';
import './ExportDialog.css';

const EnhancedExportDialog = ({ isOpen, onClose, plantUMLCode, currentFile }) => {
  const [selectedFormat, setSelectedFormat] = useState(EXPORT_FORMATS.SVG);
  const [customFilename, setCustomFilename] = useState('');
  const [includeTimestamp, setIncludeTimestamp] = useState(true);
  const [showAdvanced, setShowAdvanced] = useState(false);
  const [pdfQuality, setPdfQuality] = useState(1.0);
  
  const { isExporting, exportProgress, exportError, exportDiagram } = useEnhancedDiagramExporter();

  if (!isOpen) return null;

  const formatOptions = [
    { 
      value: EXPORT_FORMATS.SVG, 
      label: 'SVG (벡터 이미지)', 
      icon: <FileImage size={16} />,
      description: '확대/축소 시 품질 손실 없음, 웹에 최적',
      recommended: true
    },
    { 
      value: EXPORT_FORMATS.PNG, 
      label: 'PNG (래스터 이미지)', 
      icon: <FileImage size={16} />,
      description: '일반적인 이미지 형식, 대부분 호환'
    },
    { 
      value: EXPORT_FORMATS.PDF, 
      label: 'PDF (문서)', 
      icon: <File size={16} />,
      description: '문서 공유 및 인쇄에 최적',
      badge: 'NEW'
    },
    { 
      value: EXPORT_FORMATS.TXT, 
      label: 'TXT (텍스트)', 
      icon: <FileText size={16} />,
      description: 'ASCII 아트 형식, 터미널에서 표시 가능'
    }
  ];

  const handleExport = async () => {
    try {
      let filename = customFilename;
      
      if (!filename) {
        const baseName = currentFile?.name?.replace('.puml', '') || 'diagram';
        filename = includeTimestamp 
          ? `${baseName}_${new Date().toISOString().slice(0, 19).replace(/:/g, '-')}.${selectedFormat}`
          : `${baseName}.${selectedFormat}`;
      } else if (!filename.includes('.')) {
        filename = `${filename}.${selectedFormat}`;
      }

      const options = {
        code: plantUMLCode,
        format: selectedFormat,
        filename
      };

      // PDF 품질 설정 추가
      if (selectedFormat === EXPORT_FORMATS.PDF) {
        options.quality = pdfQuality;
      }

      const result = await exportDiagram(options);
      
      if (result.success) {
        // 성공 알림 (선택사항)
        setTimeout(() => {
          onClose();
        }, 1500);
      }
      
    } catch (error) {
      console.error('내보내기 실패:', error);
    }
  };

  return (
    <div className="export-dialog-overlay">
      <div className="export-dialog">
        <div className="export-header">
          <h3>다이어그램 내보내기</h3>
          <button className="close-btn" onClick={onClose}>
            <X size={20} />
          </button>
        </div>

        <div className="export-content">
          {/* 형식 선택 */}
          <div className="format-selection">
            <label className="section-label">내보내기 형식</label>
            <div className="format-options">
              {formatOptions.map((option) => (
                <div 
                  key={option.value}
                  className={`format-option ${selectedFormat === option.value ? 'selected' : ''}`}
                  onClick={() => setSelectedFormat(option.value)}
                >
                  <div className="format-option-header">
                    <div className="format-icon">
                      {option.icon}
                    </div>
                    <div className="format-info">
                      <span className="format-label">
                        {option.label}
                        {option.recommended && (
                          <span className="format-badge recommended">추천</span>
                        )}
                        {option.badge && (
                          <span className="format-badge new">{option.badge}</span>
                        )}
                      </span>
                      <span className="format-description">{option.description}</span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* 파일명 설정 */}
          <div className="filename-section">
            <label className="section-label">파일명</label>
            <input
              type="text"
              className="filename-input"
              placeholder={`diagram_${new Date().toISOString().slice(0, 19).replace(/:/g, '-')}`}
              value={customFilename}
              onChange={(e) => setCustomFilename(e.target.value)}
            />
            <label className="checkbox-label">
              <input
                type="checkbox"
                checked={includeTimestamp}
                onChange={(e) => setIncludeTimestamp(e.target.checked)}
              />
              <span>타임스탬프 포함</span>
            </label>
          </div>

          {/* 고급 옵션 */}
          <div className="advanced-section">
            <button 
              className="advanced-toggle"
              onClick={() => setShowAdvanced(!showAdvanced)}
            >
              <Settings size={16} />
              <span>고급 옵션</span>
              <span className={`toggle-icon ${showAdvanced ? 'open' : ''}`}>▼</span>
            </button>
            
            {showAdvanced && (
              <div className="advanced-options">
                {selectedFormat === EXPORT_FORMATS.PDF && (
                  <div className="quality-setting">
                    <label className="section-label">
                      PDF 품질: {Math.round(pdfQuality * 100)}%
                    </label>
                    <input
                      type="range"
                      min="0.5"
                      max="2.0"
                      step="0.1"
                      value={pdfQuality}
                      onChange={(e) => setPdfQuality(parseFloat(e.target.value))}
                      className="quality-slider"
                    />
                    <div className="quality-info">
                      <span>낮음 (빠름)</span>
                      <span>높음 (고품질)</span>
                    </div>
                  </div>
                )}
                
                {selectedFormat === EXPORT_FORMATS.PNG && (
                  <div className="png-info">
                    <p className="format-note">
                      💡 PNG는 투명 배경을 지원하지 않습니다. 
                      투명 배경이 필요한 경우 SVG를 사용하세요.
                    </p>
                  </div>
                )}
                
                {selectedFormat === EXPORT_FORMATS.SVG && (
                  <div className="svg-info">
                    <p className="format-note">
                      💡 SVG는 벡터 형식으로 크기 조정 시 품질이 유지됩니다.
                      웹 사용 및 고품질 인쇄에 최적입니다.
                    </p>
                  </div>
                )}
              </div>
            )}
          </div>

          {/* 진행 상황 */}
          {isExporting && (
            <div className="export-progress">
              <div className="progress-info">
                <Loader size={16} className="spinning" />
                <span>
                  {selectedFormat === EXPORT_FORMATS.PDF ? 'PDF 생성 중...' : '내보내는 중...'} 
                  {exportProgress}%
                </span>
              </div>
              <div className="progress-bar">
                <div 
                  className="progress-fill" 
                  style={{ width: `${exportProgress}%` }}
                />
              </div>
              {selectedFormat === EXPORT_FORMATS.PDF && exportProgress < 50 && (
                <div className="progress-detail">SVG 생성 중...</div>
              )}
              {selectedFormat === EXPORT_FORMATS.PDF && exportProgress >= 50 && exportProgress < 90 && (
                <div className="progress-detail">PDF 변환 중...</div>
              )}
            </div>
          )}

          {/* 오류 표시 */}
          {exportError && (
            <div className="export-error">
              <span>오류: {exportError}</span>
              {selectedFormat === EXPORT_FORMATS.PDF && (
                <div className="error-help">
                  PDF 생성 중 문제가 발생했습니다. SVG 형식을 시도해보세요.
                </div>
              )}
            </div>
          )}
        </div>

        <div className="export-actions">
          <button 
            className="cancel-btn" 
            onClick={onClose}
            disabled={isExporting}
          >
            취소
          </button>
          <button 
            className="export-btn" 
            onClick={handleExport}
            disabled={isExporting || !plantUMLCode?.trim()}
          >
            <Download size={16} />
            {isExporting ? '내보내는 중...' : '내보내기'}
          </button>
        </div>
      </div>
    </div>
  );
};

export default EnhancedExportDialog;
