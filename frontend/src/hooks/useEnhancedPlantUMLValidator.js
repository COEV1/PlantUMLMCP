    // 로컬 상태 업데이트
import { useState, useCallback, useEffect } from 'react';

// 오류 심각도 상수
const ERROR_SEVERITY = {
  ERROR: 'error',
  WARNING: 'warning',
  INFO: 'info'
};

const useEnhancedPlantUMLValidator = (code) => {
  const [validationResults, setValidationResults] = useState([]);
  const [syntaxScore, setSyntaxScore] = useState(100);
  const [diagramType, setDiagramType] = useState('unknown');
  const [suggestions, setSuggestions] = useState([]);
  const [autoFixAvailable, setAutoFixAvailable] = useState(false);

  // 향상된 검증 로직
  const validateCode = useCallback((code) => {
    const errors = [];
    
    setValidationResults(errors);
    const errorCount = errors.filter(e => e.severity === ERROR_SEVERITY.ERROR).length;
    const warningCount = errors.filter(e => e.severity === ERROR_SEVERITY.WARNING).length;
    const localScore = Math.max(0, 100 - (errorCount * 15) - (warningCount * 5));
    
    setSyntaxScore(localScore);
    setDiagramType(detectDiagramType(code));
    setSuggestions([]);
    setAutoFixAvailable(errors.some(e => e.autoFix));
    
    return errors;
  }, []);

  // 다이어그램 타입 감지 (클라이언트 버전)
  const detectDiagramType = useCallback((code) => {
    const codeLower = code.toLowerCase();
    
    if (codeLower.includes('@startmindmap')) return 'mindmap';
    if (codeLower.includes('@startgantt')) return 'gantt';
    if (codeLower.includes('class ') || codeLower.includes('interface ')) return 'class';
    if (codeLower.includes('participant') || codeLower.includes('actor')) return 'sequence';
    if (codeLower.includes('state ') || codeLower.includes('[*]')) return 'state';
    if (codeLower.includes('usecase') || codeLower.includes('actor ')) return 'usecase';
    if (codeLower.includes('component') || codeLower.includes('package ')) return 'component';
    if (codeLower.includes('start') || codeLower.includes('stop')) return 'activity';
    
    return 'general';
  }, []);

  // 자동 수정 적용
  const applyAutoFix = useCallback(async (code, errorId) => {
    try {
      const response = await fetch('/api/plantuml/auto-fix', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          code: code,
          format: 'svg'
        })
      });

      const result = await response.json();
      
      if (result.success && result.fixed) {
        return result.fixed_code;
      } else {
        // 로컬 자동 수정 fallback
        const error = validationResults.find(err => err.id === errorId);
        if (error?.autoFixCode) {
          return error.autoFixCode;
        }
      }
    } catch (error) {
      console.error('자동 수정 실패:', error);
      // 로컬 자동 수정 fallback
      const localError = validationResults.find(err => err.id === errorId);
      if (localError?.autoFixCode) {
        return localError.autoFixCode;
      }
    }
    
    return code;
  }, [validationResults]);

  // 전체 자동 수정
  const applyAllAutoFixes = useCallback(async (code) => {
    try {
      const response = await fetch('/api/plantuml/auto-fix', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          code: code,
          format: 'svg'
        })
      });

      const result = await response.json();
      
      if (result.success && result.fixed) {
        return {
          success: true,
          fixedCode: result.fixed_code,
          fixesApplied: result.fixes_applied || 0
        };
      }
    } catch (error) {
      console.error('전체 자동 수정 실패:', error);
    }
    
    // 로컬 자동 수정 fallback
    let fixedCode = code;
    let fixesApplied = 0;
    
    for (const error of validationResults) {
      if (error.autoFix && error.autoFixCode) {
        fixedCode = error.autoFixCode;
        fixesApplied++;
        break; // 첫 번째 수정만 적용
      }
    }
    
    return {
      success: fixesApplied > 0,
      fixedCode,
      fixesApplied
    };
  }, [validationResults]);

  // 오류 통계
  const errorStats = useMemo(() => {
    const stats = {
      total: validationResults.length,
      errors: validationResults.filter(e => e.severity === ERROR_SEVERITY.ERROR).length,
      warnings: validationResults.filter(e => e.severity === ERROR_SEVERITY.WARNING).length,
      info: validationResults.filter(e => e.severity === ERROR_SEVERITY.INFO).length
    };
    return stats;
  }, [validationResults]);

  // 검증 상태
  const validationStatus = useMemo(() => ({
    hasErrors: errorStats.errors > 0,
    hasWarnings: errorStats.warnings > 0,
    isValid: errorStats.errors === 0,
    canAutoFix: autoFixAvailable,
    score: syntaxScore,
    grade: syntaxScore >= 90 ? 'A' : syntaxScore >= 80 ? 'B' : syntaxScore >= 70 ? 'C' : 'D'
  }), [errorStats, autoFixAvailable, syntaxScore]);

  return {
    // 상태
    validationResults,
    isValidating,
    syntaxScore,
    diagramType,
    suggestions,
    autoFixAvailable,
    errorStats,
    validationStatus,
    
    // 메서드
    validateCode: validateCodeEnhanced,
    applyAutoFix,
    applyAllAutoFixes,
    
    // 편의 속성 (하위 호환성)
    hasErrors: validationStatus.hasErrors,
    hasWarnings: validationStatus.hasWarnings,
    isValid: validationStatus.isValid,
    canAutoFix: validationStatus.canAutoFix
  };
};

// 기존 훅과의 호환성을 위한 별칭
export const usePlantUMLValidator = useEnhancedPlantUMLValidator;
