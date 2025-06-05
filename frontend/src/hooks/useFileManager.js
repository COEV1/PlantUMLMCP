/**
 * 파일 관리 훅
 */
import { useState, useCallback, useEffect } from 'react';
import { fileSystemAPI } from '../services/api';

export const useFileManager = (options = {}) => {
  const { onFileChange, onError } = options;
  const [currentFile, setCurrentFile] = useState(null);
  const [files, setFiles] = useState([]);
  const [isDirty, setIsDirty] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const loadFiles = useCallback(async () => {
    setLoading(true);
    try {
      const response = await fileSystemAPI.listFiles();
      setFiles(response.data || []);
    } catch (err) {
      setError('파일을 불러올 수 없습니다.');
      onError?.(err);
    } finally {
      setLoading(false);
    }
  }, [onError]);

  const loadFile = useCallback(async (filePath) => {
    setLoading(true);
    try {
      const response = await fileSystemAPI.readFile(filePath);
      if (response.data) {
        const file = { ...response.data, id: filePath, path: filePath };
        setCurrentFile(file);
        setIsDirty(false);
        onFileChange?.(file);
        return file;
      }
    } catch (err) {
      setError('파일을 읽을 수 없습니다.');
      onError?.(err);
    } finally {
      setLoading(false);
    }
  }, [onFileChange, onError]);

  const saveFile = useCallback(async (filePath, content) => {
    setLoading(true);
    try {
      const fileData = {
        path: filePath, content,
        metadata: { lastModified: new Date().toISOString(), size: content.length }
      };
      
      const response = await fileSystemAPI.createFile(fileData);
      if (response.data) {
        setIsDirty(false);
        return true;
      }
    } catch (err) {
      setError('파일을 저장할 수 없습니다.');
      onError?.(err);
      return false;
    } finally {
      setLoading(false);
    }
  }, [onError]);
  useEffect(() => { loadFiles(); }, [loadFiles]);

  return {
    currentFile, files, isDirty, loading, error,
    loadFiles, loadFile, saveFile,
    updateContent: (content) => {
      setCurrentFile(prev => ({ ...prev, content }));
      setIsDirty(true);
    }
  };
};

export const useFileDownload = () => {
  const downloadFile = useCallback((content, filename, mimeType = 'text/plain') => {
    const blob = new Blob([content], { type: mimeType });
    const url = URL.createObjectURL(blob);
    
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    
    URL.revokeObjectURL(url);
  }, []);

  return { downloadFile };
};
