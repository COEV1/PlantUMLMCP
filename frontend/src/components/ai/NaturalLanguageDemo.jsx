import React from 'react';

const NaturalLanguageDemo = () => {
  return (
    <div className="p-4 bg-blue-50 border border-blue-200 rounded-lg">
      <h3 className="text-lg font-semibold text-blue-800 mb-3">
        🤖 자연어 다이어그램 생성 (AI 연동)
      </h3>
      <div className="text-sm text-blue-700">
        <p className="mb-2">AI와 자연어로 대화하여 다이어그램을 생성할 수 있습니다:</p>
        <ul className="list-disc list-inside space-y-1">
          <li>🎯 <strong>자연어 입력</strong>: "사용자 로그인 시퀀스 다이어그램 만들어줘"</li>
          <li>🤖 <strong>AI 분석</strong>: Claude/GPT가 요구사항 분석</li>
          <li>📊 <strong>자동 생성</strong>: PlantUML 코드 자동 생성</li>
          <li>🔄 <strong>반복 개선</strong>: 피드백을 통한 지속적 개선</li>
          <li>📱 <strong>반응형 디자인</strong>: 모든 화면 크기 지원</li>
          <li>⚡ <strong>실시간 처리</strong>: 빠른 응답과 실시간 피드백</li>
        </ul>
      </div>
    </div>
  );
};

export default NaturalLanguageDemo;
