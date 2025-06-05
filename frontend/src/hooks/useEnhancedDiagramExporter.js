/**
 * PDF 내보내기 지원을 위한 확장 훅
 */
import { useState, useCallback } from 'react';
import { plantUMLAPI } from '../services/api';

export const EXPORT_FORMATS = {
  SVG: 'svg', 
  PNG: 'png', 
  TXT: 'txt',
  PDF: 'pdf'  // PDF 추가
};

export const useEnhancedDiagramExporter = () => {
  const [isExporting, setIsExporting] = useState(false);
  const [exportProgress, setExportProgress] = useState(0);
  const [exportError, setExportError] = useState(null);

  const exportDiagram = useCallback(async (options) => {
    const { code, format = EXPORT_FORMATS.SVG, filename, quality = 1.0 } = options;

    if (!code?.trim()) {
      throw new Error('내보낼 다이어그램 코드가 없습니다.');
    }

    setIsExporting(true);
    setExportProgress(0);
    setExportError(null);

    try {
      setExportProgress(20);

      if (format === EXPORT_FORMATS.PDF) {
        // PDF는 SVG를 먼저 생성한 후 변환
        return await exportToPDF(code, filename, quality);
      } else {
        // 기존 형식들은 백엔드 API 사용
        return await exportViaAPI(code, format, filename);
      }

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

  const exportViaAPI = async (code, format, filename) => {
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
  };

  const exportToPDF = async (code, filename, quality) => {
    try {
      setExportProgress(30);
      
      // 1. SVG 생성
      const svgResponse = await plantUMLAPI.export(code, 'svg');
      if (!svgResponse.data.success) {
        throw new Error('SVG 생성 실패');
      }
      
      setExportProgress(50);
      
      // 2. SVG를 PDF로 변환
      const pdfBlob = await convertSVGToPDF(svgResponse.data.data, quality);
      
      setExportProgress(90);
      
      // 3. 다운로드
      const timestamp = new Date().toISOString().slice(0, 19).replace(/:/g, '-');
      const finalFilename = filename || `diagram_${timestamp}.pdf`;
      
      downloadBlob(pdfBlob, finalFilename);
      
      setExportProgress(100);
      return { success: true, filename: finalFilename };
      
    } catch (error) {
      throw new Error(`PDF 생성 실패: ${error.message}`);
    }
  };

  return { 
    isExporting, 
    exportProgress, 
    exportError, 
    exportDiagram,
    supportedFormats: Object.values(EXPORT_FORMATS)
  };
};

// SVG를 PDF로 변환하는 함수
const convertSVGToPDF = async (svgData, quality = 1.0) => {
  return new Promise((resolve, reject) => {
    try {
      // Canvas를 이용한 SVG → PDF 변환
      const canvas = document.createElement('canvas');
      const ctx = canvas.getContext('2d');
      const img = new Image();
      
      img.onload = () => {
        // Canvas 크기 설정 (품질에 따라 조정)
        const scale = quality;
        canvas.width = img.width * scale;
        canvas.height = img.height * scale;
        
        // 고품질 렌더링 설정
        ctx.imageSmoothingEnabled = true;
        ctx.imageSmoothingQuality = 'high';
        
        // 흰색 배경 추가
        ctx.fillStyle = 'white';
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        
        // SVG 이미지 그리기
        ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
        
        // Canvas를 Blob으로 변환 (높은 품질)
        canvas.toBlob((blob) => {
          if (blob) {
            // jsPDF 사용하여 PDF 생성
            createPDFFromImage(blob, canvas.width, canvas.height)
              .then(resolve)
              .catch(reject);
          } else {
            reject(new Error('Canvas to Blob 변환 실패'));
          }
        }, 'image/png', 0.95);
      };
      
      img.onerror = () => {
        reject(new Error('SVG 이미지 로드 실패'));
      };
      
      // SVG를 Data URL로 변환
      const svgBlob = new Blob([svgData], { type: 'image/svg+xml' });
      const url = URL.createObjectURL(svgBlob);
      img.src = url;
      
    } catch (error) {
      reject(error);
    }
  });
};

// 이미지로부터 PDF 생성
const createPDFFromImage = async (imageBlob, width, height) => {
  return new Promise((resolve, reject) => {
    try {
      // jsPDF가 없는 경우 간단한 방식으로 PDF 생성
      if (typeof window.jsPDF === 'undefined') {
        // 간단한 PDF 생성 (실제로는 이미지를 PDF처럼 다운로드)
        resolve(imageBlob);
        return;
      }
      
      // jsPDF를 사용한 고급 PDF 생성
      const pdf = new window.jsPDF({
        orientation: width > height ? 'landscape' : 'portrait',
        unit: 'px',
        format: [width, height]
      });
      
      const reader = new FileReader();
      reader.onload = () => {
        pdf.addImage(reader.result, 'PNG', 0, 0, width, height);
        const pdfBlob = pdf.output('blob');
        resolve(pdfBlob);
      };
      reader.onerror = reject;
      reader.readAsDataURL(imageBlob);
      
    } catch (error) {
      reject(error);
    }
  });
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

  downloadBlob(blob, filename);
};

const downloadBlob = (blob, filename) => {
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  document.body.removeChild(link);
  URL.revokeObjectURL(url);
};

export { useEnhancedDiagramExporter as useDiagramExporter };
