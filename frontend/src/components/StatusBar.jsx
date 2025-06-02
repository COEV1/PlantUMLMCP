import React from 'react';
import { FileText, Wifi, WifiOff } from 'lucide-react';

const StatusBar = ({ currentFile, isOnline, codeLength }) => {
  const formatFileSize = (length) => {
    if (length < 1024) return `${length} bytes`;
    if (length < 1024 * 1024) return `${(length / 1024).toFixed(1)} KB`;
    return `${(length / (1024 * 1024)).toFixed(1)} MB`;
  };

  return (
    <div className="status-bar">
      <div className="status-left">
        <div className="status-item">
          <FileText size={14} />
          <span>{currentFile ? currentFile.name : 'No file selected'}</span>
        </div>
        
        <div className="status-item">
          <span>Length: {formatFileSize(codeLength)}</span>
        </div>
      </div>
      
      <div className="status-right">
        <div className={`status-item connection ${isOnline ? 'online' : 'offline'}`}>
          {isOnline ? <Wifi size={14} /> : <WifiOff size={14} />}
          <span>{isOnline ? 'Online' : 'Offline'}</span>
        </div>
        
        <div className="status-item">
          <span>PlantUML Mode</span>
        </div>
      </div>
    </div>
  );
};

export default StatusBar;
