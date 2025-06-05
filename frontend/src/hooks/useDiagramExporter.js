import { useState, useCallback } from 'react';
import { plantUMLAPI } from '../services/api';

export const EXPORT_FORMATS = {
  SVG: 'svg', PNG: 'png', TXT: 'txt'
};

export const useDiagramExporter = () => {
  const [isExporting, setIsExporting] = useState(false);
  const [exportProgress, setExportProgress] = useState(0);
  const [exportError, setExportError] = useState(null);

  const exportDiagram = useCallback(async (options) => {
    const { code, format = EXPORT_FORMATS.SVG, filename } = options;

    if (!code?.trim()) {
      throw new Error('내보낼 다이어그램 코드가 없습니다.');
    }

    setIsExporting(true);
    setExportProgress(0);
    setExportError(null);

    try {
      setExportProgress(30);
      const response = await plantUMLAPI.export(code, format);
      setExportProgress(70);

      if (!response.data.success) {
        throw new Error(response.data.error || '렌더링 실패');
      }

      const timestamp = new Date().toISOString().slice(0, 19).replace(/:/g, '-');
      const finalFilename = filename || `diagram_${timestamp}.${format}`;

      downloadFile(
        response.data.data, 
        finalFilename, 
        format,
        response.data.mime_type
      );
      
      setExportProgress(100);
      return { success: true, filename: finalFilename };

    } catch (error) {
      console.error('내보내기 실패:', error);
      setExportError(error.message);
      throw error;
    } finally {
      setIsExporting(false);
      setTimeout(() => {
        setExportProgress(0);
        setExportError(null);
      }, 2000);
    }
  }, []);

  return { isExporting, exportProgress, exportError, exportDiagram };
};

const downloadFile = (data, filename, format, mimeType) => {
  let blob;
  
  if (format === EXPORT_FORMATS.PNG) {
    // PNG는 base64로 인코딩되어 있으므로 디코딩
    const binaryString = atob(data);
    const bytes = new Uint8Array(binaryString.length);
    for (let i = 0; i < binaryString.length; i++) {
      bytes[i] = binaryString.charCodeAt(i);
    }
    blob = new Blob([bytes], { type: mimeType || 'image/png' });
  } else {
    // SVG, TXT는 텍스트 데이터
    blob = new Blob([data], { type: mimeType || 'text/plain' });
  }

  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
};
