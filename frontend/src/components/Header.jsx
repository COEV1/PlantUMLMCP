import React from 'react';
import { Monitor, Sun, Moon, Wifi, WifiOff } from 'lucide-react';

const Header = ({ theme, onThemeToggle, isOnline }) => {
  return (
    <header className="header">
      <div className="header-left">
        <div className="logo">
          <Monitor size={24} />
          <span>PlantUMLMCP</span>
        </div>
        <div className="connection-status">
          {isOnline ? (
            <div className="status online">
              <Wifi size={16} />
              <span>Online</span>
            </div>
          ) : (
            <div className="status offline">
              <WifiOff size={16} />
              <span>Offline</span>
            </div>
          )}
        </div>
      </div>
      
      <div className="header-right">
        <button 
          className="theme-toggle"
          onClick={onThemeToggle}
          aria-label="테마 변경"
        >
          {theme === 'light' ? <Moon size={20} /> : <Sun size={20} />}
        </button>
      </div>
    </header>
  );
};

export default Header;
