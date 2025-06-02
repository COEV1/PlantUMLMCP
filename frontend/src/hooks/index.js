import { useState, useEffect } from 'react';
import { getFromLocalStorage, saveToLocalStorage } from '../utils/plantUMLUtils';

/**
 * 로컬 스토리지와 동기화되는 상태 관리 훅
 * @param {string} key - 로컬스토리지 키
 * @param {*} defaultValue - 기본값
 * @returns {[value, setValue]} - 상태 값과 설정 함수
 */
export const useLocalStorage = (key, defaultValue) => {
  const [value, setValue] = useState(() => {
    return getFromLocalStorage(key, defaultValue);
  });

  const setStoredValue = (newValue) => {
    setValue(newValue);
    saveToLocalStorage(key, newValue);
  };

  return [value, setStoredValue];
};

/**
 * 온라인/오프라인 상태를 추적하는 훅
 * @returns {boolean} - 온라인 상태
 */
export const useOnlineStatus = () => {
  const [isOnline, setIsOnline] = useState(navigator.onLine);

  useEffect(() => {
    const handleOnline = () => setIsOnline(true);
    const handleOffline = () => setIsOnline(false);

    window.addEventListener('online', handleOnline);
    window.addEventListener('offline', handleOffline);

    return () => {
      window.removeEventListener('online', handleOnline);
      window.removeEventListener('offline', handleOffline);
    };
  }, []);

  return isOnline;
};

/**
 * 키보드 단축키를 처리하는 훅
 * @param {Object} shortcuts - 단축키 맵핑 객체
 */
export const useKeyboardShortcuts = (shortcuts) => {
  useEffect(() => {
    const handleKeyDown = (event) => {
      const { ctrlKey, metaKey, shiftKey, altKey, key } = event;
      
      Object.entries(shortcuts).forEach(([shortcut, handler]) => {
        const keys = shortcut.split('+').map(k => k.trim().toLowerCase());
        const hasCtrl = keys.includes('ctrl') && (ctrlKey || metaKey);
        const hasShift = keys.includes('shift') && shiftKey;
        const hasAlt = keys.includes('alt') && altKey;
        const mainKey = keys.filter(k => !['ctrl', 'shift', 'alt'].includes(k))[0];
        
        if (key.toLowerCase() === mainKey) {
          if ((!keys.includes('ctrl') || hasCtrl) &&
              (!keys.includes('shift') || hasShift) &&
              (!keys.includes('alt') || hasAlt)) {
            event.preventDefault();
            handler();
          }
        }
      });
    };

    document.addEventListener('keydown', handleKeyDown);
    return () => document.removeEventListener('keydown', handleKeyDown);
  }, [shortcuts]);
};
