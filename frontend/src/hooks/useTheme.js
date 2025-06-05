import { useState, useEffect, useCallback } from 'react';

export const THEMES = { LIGHT: 'light', DARK: 'dark', SYSTEM: 'system' };

export const useTheme = () => {
  const [theme, setTheme] = useState(THEMES.LIGHT);
  const [systemTheme, setSystemTheme] = useState(THEMES.LIGHT);
  const [isTransitioning, setIsTransitioning] = useState(false);

  useEffect(() => {
    const mediaQuery = window.matchMedia('(prefers-color-scheme: dark)');
    const handleSystemThemeChange = (e) => {
      setSystemTheme(e.matches ? THEMES.DARK : THEMES.LIGHT);
    };
    setSystemTheme(mediaQuery.matches ? THEMES.DARK : THEMES.LIGHT);
    mediaQuery.addEventListener('change', handleSystemThemeChange);
    return () => mediaQuery.removeEventListener('change', handleSystemThemeChange);
  }, []);

  useEffect(() => {
    const savedTheme = localStorage.getItem('plantumlmcp-theme');
    if (savedTheme && Object.values(THEMES).includes(savedTheme)) {
      setTheme(savedTheme);
    } else {
      setTheme(THEMES.SYSTEM);
    }
  }, []);

  const appliedTheme = theme === THEMES.SYSTEM ? systemTheme : theme;

  useEffect(() => {
    setIsTransitioning(true);
    document.documentElement.classList.add('theme-transitioning');
    document.documentElement.setAttribute('data-theme', appliedTheme);
    const timeout = setTimeout(() => {
      setIsTransitioning(false);
      document.documentElement.classList.remove('theme-transitioning');
    }, 200);
    return () => clearTimeout(timeout);
  }, [appliedTheme]);

  const setThemePreference = useCallback((newTheme) => {
    setTheme(newTheme);
    localStorage.setItem('plantumlmcp-theme', newTheme);
  }, []);

  const toggleLightDark = useCallback(() => {
    const newTheme = appliedTheme === THEMES.LIGHT ? THEMES.DARK : THEMES.LIGHT;
    setThemePreference(newTheme);
  }, [appliedTheme, setThemePreference]);

  return {
    theme, appliedTheme, systemTheme, isTransitioning,
    setTheme: setThemePreference, toggleLightDark,
    isDark: appliedTheme === THEMES.DARK,
    isLight: appliedTheme === THEMES.LIGHT,
    isSystemTheme: theme === THEMES.SYSTEM
  };
};
