import React, { useState, useEffect } from 'react';
import { CheckCircle, XCircle, AlertCircle, Loader2 } from 'lucide-react';
import { systemAPI, plantUMLAPI, fileSystemAPI } from '../services/api';

const APIConnectionTest = () => {
  const [tests, setTests] = useState([
    { name: '헬스체크', status: 'pending', error: null },
    { name: 'PlantUML 엔진 테스트', status: 'pending', error: null },
    { name: '워크스페이스 초기화', status: 'pending', error: null },
    { name: 'PlantUML 렌더링 테스트', status: 'pending', error: null },
  ]);
  const [isRunning, setIsRunning] = useState(false);

  const updateTestStatus = (index, status, error = null) => {
    setTests(prev => prev.map((test, i) => 
      i === index ? { ...test, status, error } : test
    ));
  };

  const runTests = async () => {
    setIsRunning(true);
    
    // 테스트 1: 헬스체크
    try {
      await systemAPI.healthCheck();
      updateTestStatus(0, 'success');
    } catch (error) {
      updateTestStatus(0, 'error', error.message);
    }

    // 테스트 2: PlantUML 엔진 테스트
    try {
      const response = await plantUMLAPI.testEngine();
      if (response.data.engine_ready) {
        updateTestStatus(1, 'success');
      } else {
        updateTestStatus(1, 'warning', 'PlantUML 엔진이 준비되지 않음');
      }
    } catch (error) {
      updateTestStatus(1, 'error', error.message);
    }

    // 테스트 3: 워크스페이스 초기화
    try {
      await fileSystemAPI.initializeWorkspace();
      updateTestStatus(2, 'success');
    } catch (error) {
      updateTestStatus(2, 'error', error.message);
    }

    // 테스트 4: PlantUML 렌더링 테스트
    try {
      const testCode = `
@startuml
Alice -> Bob: Hello
Bob -> Alice: Hi!
@enduml
      `.trim();
      
      const response = await plantUMLAPI.render(testCode, 'svg');
      if (response.data.success) {
        updateTestStatus(3, 'success');
      } else {
        updateTestStatus(3, 'error', response.data.error || '렌더링 실패');
      }
    } catch (error) {
      updateTestStatus(3, 'error', error.message);
    }

    setIsRunning(false);
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'success':
        return <CheckCircle className="w-5 h-5 text-green-500" />;
      case 'error':
        return <XCircle className="w-5 h-5 text-red-500" />;
      case 'warning':
        return <AlertCircle className="w-5 h-5 text-yellow-500" />;
      case 'pending':
        return <div className="w-5 h-5 rounded-full bg-gray-300" />;
      default:
        return <Loader2 className="w-5 h-5 text-blue-500 animate-spin" />;
    }
  };

  return (
    <div className="p-6 bg-white rounded-lg shadow-md">
      <h2 className="text-xl font-bold mb-4">API 연결 테스트</h2>
      
      <button
        onClick={runTests}
        disabled={isRunning}
        className="mb-4 px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600 disabled:opacity-50"
      >
        {isRunning ? (
          <>
            <Loader2 className="w-4 h-4 mr-2 animate-spin inline" />
            테스트 실행 중...
          </>
        ) : (
          'API 테스트 실행'
        )}
      </button>

      <div className="space-y-3">
        {tests.map((test, index) => (
          <div key={index} className="flex items-center space-x-3 p-3 border rounded">
            {getStatusIcon(test.status)}
            <div className="flex-1">
              <div className="font-medium">{test.name}</div>
              {test.error && (
                <div className="text-sm text-red-600 mt-1">{test.error}</div>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default APIConnectionTest;