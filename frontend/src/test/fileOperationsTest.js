/**
 * 파일 저장/불러오기 기능 테스트
 */

const testFileOperations = async () => {
  console.log('🗂️ 파일 저장/불러오기 테스트 시작');
  
  // 테스트 시나리오
  const testCases = [
    {
      name: '새 파일 생성',
      fileName: 'test_sequence.puml',
      content: `@startuml
participant User
participant System
User -> System: Login
System --> User: Success
@enduml`
    },
    {
      name: '클래스 다이어그램 저장',
      fileName: 'test_class.puml', 
      content: `@startuml
class User {
  +name: String
  +login()
}
@enduml`
    },
    {
      name: '긴 파일명 테스트',
      fileName: 'very_long_file_name_with_multiple_words_and_numbers_123.puml',
      content: `@startuml
start
:Test Action;
stop
@enduml`
    }
  ];

  console.log(`📋 ${testCases.length}개의 테스트 케이스 준비됨`);
  
  return {
    testCases,
    
    // 성능 테스트 함수
    measureFileOperation: (operationType) => {
      const startTime = performance.now();
      return () => {
        const endTime = performance.now();
        console.log(`⏱️ ${operationType}: ${(endTime - startTime).toFixed(2)}ms`);
      };
    },
    
    // 파일 크기 테스트
    testLargeFile: () => {
      const largeContent = '@startuml\n' + 
        Array(1000).fill('Alice -> Bob: Message').join('\n') + 
        '\n@enduml';
      return {
        fileName: 'large_test.puml',
        content: largeContent,
        size: largeContent.length
      };
    },
    
    // 특수 문자 테스트
    testSpecialChars: () => ({
      fileName: 'special_chars_한글_테스트.puml',
      content: `@startuml
' 한글 주석 테스트
participant "사용자" as user
participant "시스템" as sys
user -> sys: 로그인 요청
sys --> user: 성공 응답
@enduml`
    })
  };
};

// 브라우저 콘솔에서 사용할 수 있는 테스트 유틸리티
if (typeof window !== 'undefined') {
  window.fileTestUtils = {
    testFileOperations,
    
    // 편의 함수들
    testSaveLoad: async (fileName, content) => {
      console.log(`💾 파일 저장 테스트: ${fileName}`);
      // 실제 앱의 파일 관리 훅을 통해 테스트
      const event = new CustomEvent('testFileSave', {
        detail: { fileName, content }
      });
      window.dispatchEvent(event);
    },
    
    testBulkOperations: async () => {
      console.log('📦 대량 파일 작업 테스트');
      const files = Array.from({length: 10}, (_, i) => ({
        name: `bulk_test_${i + 1}.puml`,
        content: `@startuml\nstart\n:Bulk Test ${i + 1};\nstop\n@enduml`
      }));
      
      for (const file of files) {
        const event = new CustomEvent('testFileSave', {
          detail: { fileName: file.name, content: file.content }
        });
        window.dispatchEvent(event);
        await new Promise(resolve => setTimeout(resolve, 100)); // 100ms 간격
      }
    },
    
    testFileValidation: () => {
      console.log('✅ 파일 검증 테스트');
      const invalidCases = [
        { name: '', content: 'test' }, // 빈 파일명
        { name: 'test.txt', content: 'test' }, // 잘못된 확장자
        { name: 'test.puml', content: '' }, // 빈 내용
      ];
      
      invalidCases.forEach((testCase, index) => {
        console.log(`❌ 무효한 케이스 ${index + 1}:`, testCase);
      });
    }
  };
  
  console.log('🛠️ 파일 테스트 유틸리티가 window.fileTestUtils에 로드되었습니다.');
  console.log('사용법: await window.fileTestUtils.testFileOperations()');
}

export default {
  testFileOperations
};
