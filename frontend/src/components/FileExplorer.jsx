import React, { useState, useEffect, useRef } from 'react';
import { 
  Folder, 
  File, 
  FolderOpen, 
  Plus, 
  Download, 
  Upload,
  RefreshCw,
  MoreVertical,
  Edit,
  Trash2,
  Copy,
  FolderPlus
} from 'lucide-react';
import { fileSystemAPI } from '../services/api';
import './FileExplorer.css';

const FileExplorer = ({ onFileSelect, currentFile, onFileCreate, onFileDelete }) => {
  const [files, setFiles] = useState([]);
  const [expandedFolders, setExpandedFolders] = useState(new Set(['root']));
  const [loading, setLoading] = useState(false);
  const [contextMenu, setContextMenu] = useState(null);
  const [selectedItem, setSelectedItem] = useState(null);
  const fileInputRef = useRef();

  // 파일 시스템 로드
  useEffect(() => {
    loadFileSystem();
  }, []);

  const loadFileSystem = async () => {
    setLoading(true);
    try {
      const response = await fileSystemAPI.listFiles();
      if (response.data) {
        setFiles(response.data);
      } else {
        // 백엔드 연결 실패 시 기본 예제 파일 표시
        setFiles(getDefaultExamples());
      }
    } catch (error) {
      console.error('파일 시스템 로드 실패:', error);
      // 오프라인 모드 - 기본 예제 파일 표시
      setFiles(getDefaultExamples());
    } finally {
      setLoading(false);
    }
  };

  const getDefaultExamples = () => {
    return [
      {
        id: 'examples',
        name: 'Examples',
        type: 'folder',
        path: '/examples',
        children: [
          {
            id: 'sequence-example',
            name: 'sequence-diagram.puml',
            type: 'file',
            path: '/examples/sequence-diagram.puml',
            content: `@startuml
!theme plain
title Sequence Diagram Example

actor User
participant Frontend
participant Backend
database Database

User -> Frontend: Login Request
Frontend -> Backend: Authenticate
Backend -> Database: Verify Credentials
Database --> Backend: User Data
Backend --> Frontend: Login Success
Frontend --> User: Welcome Dashboard
@enduml`
          },
          {
            id: 'class-example',
            name: 'class-diagram.puml',
            type: 'file',
            path: '/examples/class-diagram.puml',
            content: `@startuml
!theme plain
title Class Diagram Example

package "User Management" {
  class User {
    -id: Long
    -username: String
    -email: String
    -password: String
    +login(): boolean
    +logout(): void
    +updateProfile(): void
  }
  
  class Profile {
    -userId: Long
    -firstName: String
    -lastName: String
    -avatar: String
    +getFullName(): String
  }
  
  User ||--|| Profile
}

package "System" {
  class AuthService {
    +authenticate(credentials): Token
    +validateToken(token): boolean
  }
  
  class UserRepository {
    +findById(id): User
    +save(user): User
    +delete(id): void
  }
}

User --> AuthService
User --> UserRepository
@enduml`
          },
          {
            id: 'usecase-example',
            name: 'usecase-diagram.puml',
            type: 'file',
            path: '/examples/usecase-diagram.puml',
            content: `@startuml
!theme plain
title Use Case Diagram Example

left to right direction

actor User
actor Admin

package "PlantUML MCP System" {
  usecase "Create Diagram" as UC1
  usecase "Edit Diagram" as UC2
  usecase "View Diagram" as UC3
  usecase "Export Diagram" as UC4
  usecase "Manage Files" as UC5
  usecase "AI Generate" as UC6
  usecase "Share Diagram" as UC7
  usecase "System Admin" as UC8
}

User --> UC1
User --> UC2
User --> UC3
User --> UC4
User --> UC5
User --> UC6
User --> UC7

Admin --> UC8
Admin --> UC5

UC6 ..> UC1 : <<include>>
UC2 ..> UC3 : <<include>>
@enduml`
          },
          {
            id: 'activity-example',
            name: 'activity-diagram.puml',
            type: 'file',
            path: '/examples/activity-diagram.puml',
            content: `@startuml
!theme plain
title Activity Diagram Example - File Processing

start

:User uploads file;
:Validate file format;

if (Valid PlantUML file?) then (yes)
  :Parse PlantUML syntax;
  :Generate diagram;
  
  if (Syntax errors?) then (yes)
    :Show error messages;
    :Allow user to edit;
    stop
  else (no)
    :Display diagram;
    :Enable export options;
  endif
  
else (no)
  :Show format error;
  :Suggest file format;
  stop
endif

:User can save/export;
stop

@enduml`
          }
        ]
      },
      {
        id: 'my-diagrams',
        name: 'My Diagrams',
        type: 'folder',
        path: '/my-diagrams',
        children: []
      }
    ];
  };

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
      setSelectedItem(file);
      onFileSelect(file);
    } else {
      toggleFolder(file.id);
    }
  };

  const handleRightClick = (e, item) => {
    e.preventDefault();
    setContextMenu({
      x: e.clientX,
      y: e.clientY,
      item: item
    });
  };

  const handleContextMenuAction = async (action, item) => {
    setContextMenu(null);
    
    switch (action) {
      case 'new-file':
        await createNewFile(item);
        break;
      case 'new-folder':
        await createNewFolder(item);
        break;
      case 'rename':
        await renameItem(item);
        break;
      case 'delete':
        await deleteItem(item);
        break;
      case 'copy':
        copyItem(item);
        break;
      default:
        break;
    }
  };

  const createNewFile = async (parentFolder) => {
    const fileName = prompt('새 파일 이름을 입력하세요:', 'new-diagram.puml');
    if (!fileName) return;

    const newFile = {
      id: `file-${Date.now()}`,
      name: fileName,
      type: 'file',
      path: `${parentFolder?.path || ''}//${fileName}`,
      content: '@startuml\n\n@enduml'
    };

    try {
      await fileSystemAPI.createFile(newFile);
      await loadFileSystem();
      onFileCreate?.(newFile);
    } catch (error) {
      // 오프라인 모드에서는 로컬 상태만 업데이트
      if (parentFolder) {
        parentFolder.children = parentFolder.children || [];
        parentFolder.children.push(newFile);
      } else {
        setFiles(prev => [...prev, newFile]);
      }
      onFileCreate?.(newFile);
    }
  };

  const createNewFolder = async (parentFolder) => {
    const folderName = prompt('새 폴더 이름을 입력하세요:', 'New Folder');
    if (!folderName) return;

    const newFolder = {
      id: `folder-${Date.now()}`,
      name: folderName,
      type: 'folder',
      path: `${parentFolder?.path || ''}//${folderName}`,
      children: []
    };

    try {
      await fileSystemAPI.createFolder(newFolder);
      await loadFileSystem();
    } catch (error) {
      // 오프라인 모드
      if (parentFolder) {
        parentFolder.children = parentFolder.children || [];
        parentFolder.children.push(newFolder);
      } else {
        setFiles(prev => [...prev, newFolder]);
      }
    }
  };

  const deleteItem = async (item) => {
    if (!confirm(`"${item.name}"을(를) 삭제하시겠습니까?`)) return;

    try {
      await fileSystemAPI.deleteItem(item.path);
      await loadFileSystem();
      onFileDelete?.(item);
    } catch (error) {
      console.error('파일 삭제 실패:', error);
    }
  };

  const handleFileUpload = (event) => {
    const file = event.target.files[0];
    if (!file) return;

    const reader = new FileReader();
    reader.onload = async (e) => {
      const content = e.target.result;
      const newFile = {
        id: `uploaded-${Date.now()}`,
        name: file.name,
        type: 'file',
        path: `//uploaded//${file.name}`,
        content: content
      };

      try {
        await fileSystemAPI.uploadFile(newFile);
        await loadFileSystem();
        onFileCreate?.(newFile);
      } catch (error) {
        // 오프라인 모드
        setFiles(prev => [...prev, newFile]);
        onFileCreate?.(newFile);
      }
    };
    reader.readAsText(file);
  };

  const renderFileItem = (item, level = 0) => {
    const isExpanded = expandedFolders.has(item.id);
    const isSelected = selectedItem?.id === item.id;

    return (
      <div key={item.id}>
        <div 
          className={`file-item ${isSelected ? 'selected' : ''} ${item.type}`}
          style={{ paddingLeft: `${level * 16 + 8}px` }}
          onClick={() => handleFileClick(item)}
          onContextMenu={(e) => handleRightClick(e, item)}
        >
          <div className="file-icon">
            {item.type === 'folder' ? (
              isExpanded ? <FolderOpen size={16} /> : <Folder size={16} />
            ) : (
              <File size={16} />
            )}
          </div>
          <span className="file-name">{item.name}</span>
          {item.type === 'folder' && (
            <button 
              className="folder-action-btn"
              onClick={(e) => {
                e.stopPropagation();
                handleRightClick(e, item);
              }}
            >
              <MoreVertical size={12} />
            </button>
          )}
        </div>
        
        {item.type === 'folder' && isExpanded && item.children && (
          <div className="folder-children">
            {item.children.length === 0 ? (
              <div className="empty-folder" style={{ paddingLeft: `${(level + 1) * 16 + 8}px` }}>
                <span className="empty-text">폴더가 비어있습니다</span>
              </div>
            ) : (
              item.children.map(child => renderFileItem(child, level + 1))
            )}
          </div>
        )}
      </div>
    );
  };

  const renderContextMenu = () => {
    if (!contextMenu) return null;

    return (
      <div 
        className="context-menu"
        style={{ left: contextMenu.x, top: contextMenu.y }}
        onClick={() => setContextMenu(null)}
      >
        <div className="context-menu-content" onClick={(e) => e.stopPropagation()}>
          {contextMenu.item.type === 'folder' && (
            <>
              <button onClick={() => handleContextMenuAction('new-file', contextMenu.item)}>
                <File size={14} />
                새 파일
              </button>
              <button onClick={() => handleContextMenuAction('new-folder', contextMenu.item)}>
                <FolderPlus size={14} />
                새 폴더
              </button>
              <div className="context-menu-divider" />
            </>
          )}
          <button onClick={() => handleContextMenuAction('rename', contextMenu.item)}>
            <Edit size={14} />
            이름 변경
          </button>
          <button onClick={() => handleContextMenuAction('copy', contextMenu.item)}>
            <Copy size={14} />
            복사
          </button>
          <div className="context-menu-divider" />
          <button 
            className="danger"
            onClick={() => handleContextMenuAction('delete', contextMenu.item)}
          >
            <Trash2 size={14} />
            삭제
          </button>
        </div>
      </div>
    );
  };

  // 컨텍스트 메뉴 닫기
  useEffect(() => {
    const handleClickOutside = () => setContextMenu(null);
    document.addEventListener('click', handleClickOutside);
    return () => document.removeEventListener('click', handleClickOutside);
  }, []);

  return (
    <div className="file-explorer">
      <div className="file-explorer-header">
        <h3>Files</h3>
        <div className="file-actions">
          <button 
            title="새 파일"
            onClick={() => createNewFile(null)}
          >
            <Plus size={16} />
          </button>
          <button 
            title="파일 업로드"
            onClick={() => fileInputRef.current?.click()}
          >
            <Upload size={16} />
          </button>
          <button 
            title="새로고침"
            onClick={loadFileSystem}
            disabled={loading}
          >
            <RefreshCw size={16} className={loading ? 'spinning' : ''} />
          </button>
        </div>
      </div>
      
      <input
        ref={fileInputRef}
        type="file"
        accept=".puml,.plantuml,.txt"
        style={{ display: 'none' }}
        onChange={handleFileUpload}
      />
      
      <div className="file-tree">
        {loading ? (
          <div className="loading-state">
            <RefreshCw size={16} className="spinning" />
            <span>파일을 불러오는 중...</span>
          </div>
        ) : files.length === 0 ? (
          <div className="empty-state">
            <p>파일이 없습니다</p>
            <button onClick={() => createNewFile(null)}>
              <Plus size={16} />
              새 파일 만들기
            </button>
          </div>
        ) : (
          files.map(item => renderFileItem(item))
        )}
      </div>
      
      {renderContextMenu()}
    </div>
  );
};

export default FileExplorer;
