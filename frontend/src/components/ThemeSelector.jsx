import React, { useState } from 'react';
import { Sun, Moon, Monitor, ChevronDown } from 'lucide-react';
import { THEMES, useTheme } from '../hooks/useTheme';
import './ThemeSelector.css';

const ThemeSelector = ({ compact = false }) => {
  const [isOpen, setIsOpen] = useState(false);
  const { theme, appliedTheme, setTheme, toggleLightDark } = useTheme();

  const themeOptions = [
    { value: THEMES.LIGHT, label: '라이트', icon: <Sun size={16} /> },
    { value: THEMES.DARK, label: '다크', icon: <Moon size={16} /> },
    { value: THEMES.SYSTEM, label: '시스템', icon: <Monitor size={16} /> }
  ];

  const currentOption = themeOptions.find(option => option.value === theme);

  if (compact) {
    return (
      <button 
        className="theme-toggle-compact"
        onClick={toggleLightDark}
        title={`${appliedTheme === THEMES.LIGHT ? '다크' : '라이트'} 테마로 변경`}
      >
        {appliedTheme === THEMES.LIGHT ? <Moon size={20} /> : <Sun size={20} />}
      </button>
    );
  }

  return (
    <div className={`theme-selector ${isOpen ? 'open' : ''}`}>
      <button 
        className="theme-selector-trigger"
        onClick={() => setIsOpen(!isOpen)}
        aria-label="테마 선택"
      >
        {currentOption?.icon}
        <span className="theme-label">{currentOption?.label}</span>
        <ChevronDown size={14} />
      </button>

      {isOpen && (
        <div className="theme-dropdown">
          {themeOptions.map(option => (
            <button
              key={option.value}
              className={`theme-option ${theme === option.value ? 'active' : ''}`}
              onClick={() => {
                setTheme(option.value);
                setIsOpen(false);
              }}
            >
              {option.icon}
              <span>{option.label}</span>
            </button>
          ))}
        </div>
      )}

      {isOpen && (
        <div className="theme-selector-overlay" onClick={() => setIsOpen(false)} />
      )}
    </div>
  );
};

export default ThemeSelector;
