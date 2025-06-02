/**
 * 컴포넌트 전반에서 사용되는 공통 유틸리티
 */

/**
 * 디바운스 함수
 * @param {Function} func - 실행할 함수
 * @param {number} wait - 대기 시간 (ms)
 * @returns {Function} - 디바운스된 함수
 */
export const debounce = (func, wait) => {
  let timeout;
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout);
      func(...args);
    };
    clearTimeout(timeout);
    timeout = setTimeout(later, wait);
  };
};

/**
 * 쓰로틀 함수
 * @param {Function} func - 실행할 함수
 * @param {number} limit - 제한 시간 (ms)
 * @returns {Function} - 쓰로틀된 함수
 */
export const throttle = (func, limit) => {
  let inThrottle;
  return function(...args) {
    if (!inThrottle) {
      func.apply(this, args);
      inThrottle = true;
      setTimeout(() => inThrottle = false, limit);
    }
  };
};

/**
 * 깊은 복사 함수
 * @param {*} obj - 복사할 객체
 * @returns {*} - 복사된 객체
 */
export const deepClone = (obj) => {
  if (obj === null || typeof obj !== 'object') return obj;
  if (obj instanceof Date) return new Date(obj.getTime());
  if (obj instanceof Array) return obj.map(item => deepClone(item));
  if (typeof obj === 'object') {
    const clonedObj = {};
    Object.keys(obj).forEach(key => {
      clonedObj[key] = deepClone(obj[key]);
    });
    return clonedObj;
  }
};

/**
 * 클래스명 결합 유틸리티
 * @param {...string} classes - 클래스명들
 * @returns {string} - 결합된 클래스명
 */
export const classNames = (...classes) => {
  return classes.filter(Boolean).join(' ');
};

/**
 * 에러 메시지 정규화
 * @param {Error|string} error - 에러 객체 또는 문자열
 * @returns {string} - 정규화된 에러 메시지
 */
export const normalizeError = (error) => {
  if (typeof error === 'string') return error;
  if (error?.message) return error.message;
  if (error?.response?.data?.detail) return error.response.data.detail;
  return '알 수 없는 오류가 발생했습니다.';
};
