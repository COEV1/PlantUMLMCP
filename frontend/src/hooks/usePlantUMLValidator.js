/**
 * PlantUML 검증 훅
 */
import { useState, useCallback, useMemo } from 'react';

export const ERROR_SEVERITY = {
  ERROR: 'error', WARNING: 'warning', INFO: 'info', HINT: 'hint'
};

export const usePlantUMLValidator = () => {
  const [validationResults, setValidationResults] = useState([]);
  const [isValidating, setIsValidating] = useState(false);

  const syntaxRules = useMemo(() => ([
    {
      id: 'missing-start',
      pattern: /^(?!.*@startuml)/i,
      severity: ERROR_SEVERITY.ERROR,
      message: '@startuml로 다이어그램을 시작해야 합니다.',
      suggestion: '@startuml을 문서 맨 위에 추가하세요.',
      autoFix: (code) => `@startuml\n${code}\n@enduml`
    },
    {
      id: 'missing-end',
      pattern: /^(?!.*@enduml)/i,
      severity: ERROR_SEVERITY.ERROR,
      message: '@enduml로 다이어그램을 종료해야 합니다.',
      suggestion: '@enduml을 문서 맨 아래에 추가하세요.',
      autoFix: (code) => code.includes('@startuml') ? `${code}\n@enduml` : code
    },
    {
      id: 'invalid-arrow',
      pattern: /[<>]\s*-\s*[<>](?![->])/,
      severity: ERROR_SEVERITY.WARNING,
      message: '잘못된 화살표 문법입니다.',
      suggestion: '->, <-, -->, <-- 등의 올바른 화살표를 사용하세요.',
      autoFix: (code) => code.replace(/([<>])\s*-\s*([<>])/g, '$1-$2')
    },
    {
      id: 'unclosed-string',
      pattern: /"[^"]*$/m,
      severity: ERROR_SEVERITY.ERROR,
      message: '닫히지 않은 문자열이 있습니다.',
      suggestion: '문자열을 따옴표로 닫아주세요.'
    }
  ]), []);

  const validateCode = useCallback(async (code) => {
    if (!code?.trim()) {
      setValidationResults([]);
      return [];
    }

    setIsValidating(true);
    const errors = [];

    try {
      const lines = code.split('\n');
      let braceCount = 0;      lines.forEach((line, index) => {
        const trimmed = line.trim();
        
        syntaxRules.forEach(rule => {
          if (rule.pattern.test(trimmed) || (rule.id.includes('missing') && rule.pattern.test(code))) {
            const isDuplicate = errors.some(err => 
              err.id === rule.id && err.line === index + 1
            );
            
            if (!isDuplicate) {
              errors.push({
                id: rule.id,
                severity: rule.severity,
                message: rule.message,
                suggestion: rule.suggestion,
                autoFix: rule.autoFix,
                line: index + 1,
                column: 1,
                context: trimmed
              });
            }
          }
        });

        const openBraces = (line.match(/\{/g) || []).length;
        const closeBraces = (line.match(/\}/g) || []).length;
        braceCount += openBraces - closeBraces;
      });

      if (braceCount !== 0) {
        errors.push({
          id: 'brace-mismatch',
          severity: ERROR_SEVERITY.ERROR,
          message: `중괄호 개수가 맞지 않습니다 (${braceCount > 0 ? '+' : ''}${braceCount})`,
          suggestion: braceCount > 0 ? `${braceCount}개의 '}'가 필요합니다.` : `${Math.abs(braceCount)}개의 '{'가 필요합니다.`,
          line: lines.length,
          column: 1
        });
      }

      setValidationResults(errors);
      return errors;

    } catch (error) {
      console.error('검증 중 오류:', error);
      const systemError = {
        id: 'validation-error',
        severity: ERROR_SEVERITY.ERROR,
        message: '코드 검증 중 오류가 발생했습니다.',
        suggestion: '코드를 다시 확인하거나 새로고침해보세요.',
        line: 1, column: 1
      };
      setValidationResults([systemError]);
      return [systemError];
    } finally {
      setIsValidating(false);
    }
  }, [syntaxRules]);

  const applyAutoFix = useCallback((code, errorId) => {
    const error = validationResults.find(err => err.id === errorId);
    if (error?.autoFix) {
      return error.autoFix(code);
    }
    return code;
  }, [validationResults]);

  const errorStats = useMemo(() => {
    const stats = {
      total: validationResults.length,
      errors: validationResults.filter(e => e.severity === ERROR_SEVERITY.ERROR).length,
      warnings: validationResults.filter(e => e.severity === ERROR_SEVERITY.WARNING).length
    };
    return stats;
  }, [validationResults]);

  return {
    validationResults, isValidating, errorStats, validateCode, applyAutoFix,
    hasErrors: errorStats.errors > 0,
    hasWarnings: errorStats.warnings > 0,
    isValid: errorStats.errors === 0,
    canAutoFix: validationResults.some(err => err.autoFix)
  };
};
