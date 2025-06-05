import React, { useState } from 'react';
import { Download, X, FileImage, FileText, Loader } from 'lucide-react';
import { EXPORT_FORMATS, useDiagramExporter } from '../hooks/useDiagramExporter';
import './ExportDialog.css';

const ExportDialog = ({ isOpen, onClose, plantUMLCode, currentFile }) => {
  const [selectedFormat, setSelectedFormat] = useState(EXPORT_FORMATS.SVG);
  const [customFilename, setCustomFilename] = useState('');
  const [includeTimestamp, setIncludeTimestamp] = useState(true);
  
  const { isExporting, exportProgress, exportError, exportDiagram } = useDiagramExporter();

  if (!isOpen) return null;

  const formatOptions = [
    { 
      value: EXPORT_FORMATS.SVG, 
      label: 'SVG (벡터 이미지)', 
      icon: <FileImage size={16} />,
      description: '확대/축소 시 품질 손실 없음'
    },
    { 
      value: EXPORT_FORMATS.PNG, 
      label: 'PNG (래스터 이미지)', 
      icon: <FileImage size={16} />,
      description: '일반적인 이미지 형식'
    },
    { 
      value: EXPORT_FORMATS.TXT, 
      label: 'TXT (텍스트)', 
      icon: <FileText size={16} />,
      description: 'ASCII 아트 형식'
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

      await exportDiagram({
        code: plantUMLCode,
        format: selectedFormat,
        filename
      });

      // 성공 시 다이얼로그 닫기
      setTimeout(() => {
        onClose();
      }, 1000);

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
          <div className="format-section">
            <h4>내보내기 형식</h4>
            <div className="format-options">
              {formatOptions.map(option => (
                <label key={option.value} className="format-option">
                  <input
                    type="radio"
                    name="format"
                    value={option.value}
                    checked={selectedFormat === option.value}
                    onChange={(e) => setSelectedFormat(e.target.value)}
                  />
                  <div className="option-content">
                    {option.icon}
                    <div className="option-info">
                      <span className="option-label">{option.label}</span>
                      <span className="option-description">{option.description}</span>
                    </div>
                  </div>
                </label>
              ))}
            </div>
          </div>

          {/* 파일명 설정 */}
          <div className="filename-section">
            <h4>파일명 설정</h4>
            <div className="filename-input">
              <input
                type="text"
                placeholder={`diagram_${new Date().toISOString().slice(0, 10)}.${selectedFormat}`}
                value={customFilename}
                onChange={(e) => setCustomFilename(e.target.value)}
              />
            </div>
            <label className="timestamp-option">
              <input
                type="checkbox"
                checked={includeTimestamp}
                onChange={(e) => setIncludeTimestamp(e.target.checked)}
              />
              <span>타임스탬프 포함</span>
            </label>
          </div>

          {/* 미리보기 정보 */}
          <div className="preview-section">
            <h4>내보내기 정보</h4>
            <div className="preview-info">
              <div className="info-row">
                <span>형식:</span>
                <span>{selectedFormat.toUpperCase()}</span>
              </div>
              <div className="info-row">
                <span>코드 길이:</span>
                <span>{plantUMLCode?.length || 0} 문자</span>
              </div>
              {currentFile && (
                <div className="info-row">
                  <span>원본 파일:</span>
                  <span>{currentFile.name}</span>
                </div>
              )}
            </div>
          </div>

          {/* 진행률 표시 */}
          {isExporting && (
            <div className="export-progress">
              <div className="progress-info">
                <Loader size={16} className="spinning" />
                <span>내보내는 중... {exportProgress}%</span>
              </div>
              <div className="progress-bar">
                <div 
                  className="progress-fill" 
                  style={{ width: `${exportProgress}%` }}
                />
              </div>
            </div>
          )}

          {/* 오류 표시 */}
          {exportError && (
            <div className="export-error">
              <span>오류: {exportError}</span>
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

export default ExportDialog;
