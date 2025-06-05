import React, { useState, useRef } from 'react';
import { 
  Folder, File, FolderOpen, Plus, Download, Upload,
  RefreshCw, MoreVertical, Edit, Trash2, Copy, FolderPlus
} from 'lucide-react';
import { useFileManager } from '../hooks/useFileManager';
import './FileExplorer.css';

const FileExplorer = ({ onFileSelect, currentFile, onFileCreate, onFileDelete }) => {
  const [expandedFolders, setExpandedFolders] = useState(new Set(['root']));
  const [contextMenu, setContextMenu] = useState(null);
  const [selectedItem, setSelectedItem] = useState(null);
  const [showNewFileDialog, setShowNewFileDialog] = useState(false);
  const [newFileName, setNewFileName] = useState('');
  const fileInputRef = useRef();

  const {
    files,
    loading,
    error,
    loadFiles,
    loadFile,
    saveFile
  } = useFileManager({
    onFileChange: onFileSelect,
    onError: (err) => console.error('파일 오류:', err)
  });

  const handleFileClick = async (file) => {
    if (file.type === 'file') {
      setSelectedItem(file.id);
      const loadedFile = await loadFile(file.path);
      if (loadedFile) {
        onFileSelect?.(loadedFile);
      }
    } else if (file.type === 'folder') {
      toggleFolder(file.id);
    }
  };

  const toggleFolder = (folderId) => {
    setExpandedFolders(prev => {
      const newSet = new Set(prev);
      if (newSet.has(folderId)) {
        newSet.delete(folderId);
      } else {
        newSet.add(folderId);
      }
      return newSet;
    });
  };

  const handleCreateNewFile = async () => {
    if (newFileName.trim()) {
      const fileName = newFileName.endsWith('.puml') ? newFileName : `${newFileName}.puml`;
      const initialContent = `@startuml
' ${fileName} 
' 여기에 PlantUML 코드를 작성하세요

@enduml`;
      
      const success = await saveFile(fileName, initialContent);
      if (success) {
        setNewFileName('');
        setShowNewFileDialog(false);
        await loadFiles(); // 파일 목록 새로고침
        onFileCreate?.(fileName);
      }
    }
  };
  const handleFileUpload = (event) => {
    const file = event.target.files[0];
    if (file && file.name.endsWith('.puml')) {
      const reader = new FileReader();
      reader.onload = async (e) => {
        const content = e.target.result;
        const success = await saveFile(file.name, content);
        if (success) {
          await loadFiles();
        }
      };
      reader.readAsText(file);
    }
  };

  const renderFileItem = (file, level = 0) => {
    const isSelected = selectedItem === file.id;
    const isExpanded = expandedFolders.has(file.id);

    return (
      <div key={file.id} className="file-item-container">
        <div 
          className={`file-item ${isSelected ? 'selected' : ''}`}
          style={{ paddingLeft: `${level * 20 + 8}px` }}
          onClick={() => handleFileClick(file)}
          onContextMenu={(e) => {
            e.preventDefault();
            setContextMenu({ x: e.clientX, y: e.clientY, file });
          }}
        >
          <div className="file-icon">
            {file.type === 'folder' ? (
              isExpanded ? <FolderOpen size={16} /> : <Folder size={16} />
            ) : (
              <File size={16} />
            )}
          </div>
          <span className="file-name">{file.name}</span>
          {file.type === 'file' && (
            <span className="file-size">
              {file.size ? `${Math.round(file.size / 1024)}KB` : ''}
            </span>
          )}
        </div>
        
        {file.type === 'folder' && isExpanded && file.children && (
          <div className="folder-children">
            {file.children.map(child => renderFileItem(child, level + 1))}
          </div>
        )}
      </div>
    );
  };

  return (
    <div className="file-explorer">
      <div className="explorer-header">
        <h3>파일 탐색기</h3>
        <div className="explorer-actions">
          <button 
            onClick={() => setShowNewFileDialog(true)} 
            title="새 파일"
            className="action-btn"
          >
            <Plus size={16} />
          </button>
          <button 
            onClick={() => fileInputRef.current?.click()} 
            title="파일 업로드"
            className="action-btn"
          >
            <Upload size={16} />
          </button>
          <button 
            onClick={loadFiles} 
            title="새로고침"
            className="action-btn"
            disabled={loading}
          >
            <RefreshCw size={16} className={loading ? 'spinning' : ''} />
          </button>
        </div>
      </div>

      {error && (
        <div className="error-message">
          {error}
        </div>
      )}

      <div className="file-list">
        {files.map(file => renderFileItem(file))}
        {files.length === 0 && !loading && (
          <div className="empty-state">
            <File size={32} />
            <span>파일이 없습니다</span>
            <button onClick={() => setShowNewFileDialog(true)}>
              새 파일 만들기
            </button>
          </div>
        )}
      </div>

      {/* 새 파일 생성 다이얼로그 */}
      {showNewFileDialog && (
        <div className="dialog-overlay">
          <div className="dialog">
            <h4>새 파일 만들기</h4>
            <input
              type="text"
              value={newFileName}
              onChange={(e) => setNewFileName(e.target.value)}
              placeholder="파일명을 입력하세요"
              autoFocus
            />
            <div className="dialog-actions">
              <button onClick={() => setShowNewFileDialog(false)}>취소</button>
              <button onClick={handleCreateNewFile}>생성</button>
            </div>
          </div>
        </div>
      )}

      <input
        ref={fileInputRef}
        type="file"
        accept=".puml"
        style={{ display: 'none' }}
        onChange={handleFileUpload}
      />
    </div>
  );
};

export default FileExplorer;
