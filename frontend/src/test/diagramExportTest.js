/**
 * 다이어그램 내보내기 기능 테스트
 */

const testDiagramExport = () => {
  console.log('📤 다이어그램 내보내기 테스트 시작');
  
  // 테스트용 다이어그램 코드들
  const testDiagrams = {
    simple: `@startuml
Alice -> Bob: Hello
Bob --> Alice: Hi
@enduml`,
    
    complex: `@startuml
!theme cerulean

title "복잡한 시퀀스 다이어그램"

participant "사용자" as User
participant "프론트엔드" as Frontend  
participant "백엔드" as Backend
database "데이터베이스" as DB

User -> Frontend: 로그인 요청
activate Frontend

Frontend -> Backend: 인증 API 호출
activate Backend

Backend -> DB: 사용자 정보 조회
activate DB
DB --> Backend: 사용자 데이터
deactivate DB

alt 인증 성공
    Backend --> Frontend: 토큰 반환
    Frontend --> User: 로그인 성공
else 인증 실패
    Backend --> Frontend: 오류 메시지
    Frontend --> User: 로그인 실패
end

deactivate Backend
deactivate Frontend

@enduml`,
    
    class: `@startuml
class User {
  +String name
  +String email
  +boolean isActive
  --
  +login(): boolean
  +logout(): void
  +updateProfile(): void
}

class UserManager {
  -List<User> users
  -Database db
  --
  +createUser(User): boolean
  +deleteUser(String): boolean
  +findUser(String): User
  +authenticate(String, String): boolean
}

interface Repository {
  +save(Object): boolean
  +findById(String): Object
  +delete(String): boolean
}

User }|--|| UserManager : manages
UserManager ..|> Repository : implements

note right of User
  사용자 엔티티는
  기본적인 인증 기능을
  제공합니다.
end note

@enduml`
  };

  const exportFormats = ['svg', 'png', 'txt'];
  
  console.log(`📋 ${Object.keys(testDiagrams).length}개의 테스트 다이어그램 준비`);
  console.log(`🎯 ${exportFormats.length}개의 내보내기 형식 테스트`);
  
  return {
    testDiagrams,
    exportFormats,
    
    // 단일 내보내기 테스트
    testSingleExport: async (diagramType, format) => {
      console.log(`🔄 ${diagramType} 다이어그램을 ${format.toUpperCase()} 형식으로 내보내기 테스트`);
      
      const startTime = performance.now();
      
      try {
        // 실제 내보내기 시뮬레이션
        const event = new CustomEvent('testDiagramExport', {
          detail: {
            code: testDiagrams[diagramType],
            format: format,
            filename: `test_${diagramType}_${Date.now()}.${format}`
          }
        });
        
        window.dispatchEvent(event);
        
        const endTime = performance.now();
        const exportTime = endTime - startTime;
        
        console.log(`✅ ${diagramType} → ${format.toUpperCase()} 내보내기 완료: ${exportTime.toFixed(2)}ms`);
        
        return { success: true, exportTime, format, diagramType };
      } catch (error) {
        console.error(`❌ ${diagramType} → ${format.toUpperCase()} 내보내기 실패:`, error);
        return { success: false, error: error.message, format, diagramType };
      }
    },
    
    // 일괄 내보내기 테스트
    testBatchExport: async () => {
      console.log('📦 일괄 내보내기 테스트 시작');
      const results = [];
      
      for (const diagramType of Object.keys(testDiagrams)) {
        for (const format of exportFormats) {
          const result = await testDiagramExport().testSingleExport(diagramType, format);
          results.push(result);
          
          // 테스트 간 간격
          await new Promise(resolve => setTimeout(resolve, 100));
        }
      }
      
      const successCount = results.filter(r => r.success).length;
      const failureCount = results.filter(r => !r.success).length;
      
      console.log(`📊 일괄 내보내기 결과: 성공 ${successCount}개, 실패 ${failureCount}개`);
      return results;
    },
    
    // 성능 벤치마크
    benchmarkExport: async () => {
      console.log('🏃‍♂️ 내보내기 성능 벤치마크');
      
      const benchmarks = {};
      
      for (const format of exportFormats) {
        const times = [];
        
        // 각 형식당 5회 테스트
        for (let i = 0; i < 5; i++) {
          const startTime = performance.now();
          
          // 간단한 다이어그램으로 테스트
          await new Promise(resolve => {
            const event = new CustomEvent('testDiagramExport', {
              detail: {
                code: testDiagrams.simple,
                format: format,
                filename: `benchmark_${format}_${i}.${format}`
              }
            });
            window.dispatchEvent(event);
            setTimeout(resolve, 50); // 시뮬레이션 지연
          });
          
          const endTime = performance.now();
          times.push(endTime - startTime);
        }
        
        benchmarks[format] = {
          avg: times.reduce((a, b) => a + b, 0) / times.length,
          min: Math.min(...times),
          max: Math.max(...times),
          times: times
        };
        
        console.log(`⚡ ${format.toUpperCase()} 평균: ${benchmarks[format].avg.toFixed(2)}ms`);
      }
      
      return benchmarks;
    },
    
    // 파일 크기 테스트
    testFileSize: () => {
      console.log('📏 다이어그램 크기별 내보내기 테스트');
      
      const sizeTests = {
        small: testDiagrams.simple,
        medium: testDiagrams.class,
        large: testDiagrams.complex + '\n' + testDiagrams.class
      };
      
      Object.entries(sizeTests).forEach(([size, code]) => {
        console.log(`📐 ${size} 다이어그램: ${code.length} 문자`);
        
        const event = new CustomEvent('testDiagramExport', {
          detail: {
            code: code,
            format: 'svg',
            filename: `size_test_${size}.svg`
          }
        });
        window.dispatchEvent(event);
      });
    },
    
    // 오류 처리 테스트
    testErrorHandling: () => {
      console.log('🚫 오류 처리 테스트');
      
      const errorCases = [
        { name: '빈 코드', code: '' },
        { name: '잘못된 문법', code: 'invalid plantuml code' },
        { name: '미완성 코드', code: '@startuml\nAlice ->' }
      ];
      
      errorCases.forEach(testCase => {
        console.log(`🧪 ${testCase.name} 테스트`);
        
        const event = new CustomEvent('testDiagramExport', {
          detail: {
            code: testCase.code,
            format: 'svg',
            filename: `error_test_${testCase.name.replace(/\s+/g, '_')}.svg`
          }
        });
        window.dispatchEvent(event);
      });
    }
  };
};

// 브라우저 테스트 도구
if (typeof window !== 'undefined') {
  window.exportTestUtils = {
    testDiagramExport,
    
    // 빠른 테스트 함수들
    quickTest: () => {
      console.log('🚀 빠른 내보내기 테스트');
      const { testSingleExport } = testDiagramExport();
      testSingleExport('simple', 'svg');
    },
    
    fullTest: async () => {
      console.log('🔬 전체 내보내기 테스트 실행');
      const { testBatchExport, benchmarkExport } = testDiagramExport();
      
      await testBatchExport();
      await benchmarkExport();
      
      console.log('✅ 전체 테스트 완료');
    },
    
    stressTest: async () => {
      console.log('💪 스트레스 테스트 실행');
      const { testSingleExport } = testDiagramExport();
      
      // 100번 연속 내보내기
      for (let i = 0; i < 100; i++) {
        await testSingleExport('simple', 'svg');
        if (i % 10 === 0) {
          console.log(`📊 진행률: ${i}/100`);
        }
      }
      
      console.log('💥 스트레스 테스트 완료');
    }
  };
  
  console.log('🛠️ 내보내기 테스트 도구가 window.exportTestUtils에 로드되었습니다.');
  console.log('사용법: window.exportTestUtils.quickTest()');
}

export default {
  testDiagramExport
};
