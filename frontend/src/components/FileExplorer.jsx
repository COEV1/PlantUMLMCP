import React, { useState, useEffect } from 'react';
import { Folder, File, FolderOpen, Plus, Download } from 'lucide-react';

const FileExplorer = ({ onFileSelect, currentFile }) => {
  const [files, setFiles] = useState([]);
  const [expandedFolders, setExpandedFolders] = useState(new Set(['root']));

  // 초기 파일 구조 설정
  useEffect(() => {
    const initialFiles = [
      {
        id: 'examples',
        name: 'Examples',
        type: 'folder',
        children: [
          {
            id: 'sequence-example',
            name: 'sequence-diagram.puml',
            type: 'file',
            content: `@startuml
Alice -> Bob: Authentication Request
Bob --> Alice: Authentication Response
@enduml`
          },
          {
            id: 'class-example',
            name: 'class-diagram.puml',
            type: 'file',
            content: `@startuml
class User {
  +String name
  +String email
  +login()
  +logout()
}
@enduml`
          }
        ]
      }
    ];
    setFiles(initialFiles);
  }, []);

  const toggleFolder = (folderId) => {
    const newExpanded = new Set(expandedFolders);
    if (newExpanded.has(folderId)) {
      newExpanded.delete(folderId);
    } else {
      newExpanded.add(folderId);
    }
    setExpandedFolders(newExpanded);
  };

  const handleFileClick = (file) => {
    if (file.type === 'file') {
      onFileSelect(file);
    } else {
      toggleFolder(file.id);
    }
  };

  const renderFileItem = (item, level = 0) => {
    const isExpanded = expandedFolders.has(item.id);
    const isSelected = currentFile?.id === item.id;

    return (
      <div key={item.id}>
        <div 
          className={`file-item ${isSelected ? 'selected' : ''}`}
          style={{ paddingLeft: `${level * 16 + 8}px` }}
          onClick={() => handleFileClick(item)}
        >
          <div className="file-icon">
            {item.type === 'folder' ? (
              isExpanded ? <FolderOpen size={16} /> : <Folder size={16} />
            ) : (
              <File size={16} />
            )}
          </div>
          <span className="file-name">{item.name}</span>
        </div>
        
        {item.type === 'folder' && isExpanded && item.children && (
          <div className="folder-children">
            {item.children.map(child => renderFileItem(child, level + 1))}
          </div>
        )}
      </div>
    );
  };

  return (
    <div className="file-explorer">
      <div className="file-explorer-header">
        <h3>Files</h3>
        <div className="file-actions">
          <button title="새 파일">
            <Plus size={16} />
          </button>
          <button title="파일 불러오기">
            <Download size={16} />
          </button>
        </div>
      </div>
      
      <div className="file-tree">
        {files.map(item => renderFileItem(item))}
      </div>
    </div>
  );
};

export default FileExplorer;
