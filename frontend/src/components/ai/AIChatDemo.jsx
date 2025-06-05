import React, { useState } from 'react';
import AIChat from './AIChat';
import { createMessage, MESSAGE_TYPES } from './types';

/**
 * AI 채팅 데모 및 테스트 컴포넌트
 */
const AIChatDemo = () => {
  const [currentPlantUMLCode, setCurrentPlantUMLCode] = useState(`@startuml
Alice -> Bob: Hello World!
Bob -> Alice: Hi there!
@enduml`);

  const handlePlantUMLUpdate = (newCode) => {
    setCurrentPlantUMLCode(newCode);
    console.log('PlantUML 코드 업데이트:', newCode);
  };

  return (
    <div style={{ 
      height: '600px', 
      width: '400px', 
      margin: '20px', 
      border: '1px solid #e5e7eb',
      borderRadius: '8px',
      overflow: 'hidden'
    }}>
      <AIChat
        currentPlantUMLCode={currentPlantUMLCode}
        onPlantUMLUpdate={handlePlantUMLUpdate}
        theme="light"
        isOnline={true}
        className="demo-chat"
      />
    </div>
  );
};

export default AIChatDemo;
