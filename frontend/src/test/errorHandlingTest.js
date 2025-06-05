/**
 * 오류 처리 및 검증 시스템 테스트
 */

const testErrorHandling = () => {
  console.log('🔍 오류 처리 및 검증 시스템 테스트');
  
  // 테스트 케이스들
  const errorTestCases = [
    {
      name: '누락된 @startuml',
      code: 'Alice -> Bob: Hello\n@enduml',
      expectedErrors: ['missing-start']
    },
    {
      name: '누락된 @enduml',
      code: '@startuml\nAlice -> Bob: Hello',
      expectedErrors: ['missing-end']
    },
    {
      name: '잘못된 화살표',
      code: '@startuml\nAlice >- Bob: Hello\n@enduml',
      expectedErrors: ['invalid-arrow']
    },
    {
      name: '닫히지 않은 문자열',
      code: '@startuml\nAlice -> Bob: "Hello\n@enduml',
      expectedErrors: ['unclosed-string']
    },
    {
      name: '중괄호 불일치',
      code: '@startuml\nclass User {\n  name: String\n@enduml',
      expectedErrors: ['brace-mismatch']
    },
    {
      name: '완벽한 코드',
      code: '@startuml\nAlice -> Bob: Hello\nBob --> Alice: Hi\n@enduml',
      expectedErrors: []
    }
  ];

  console.log(`📋 ${errorTestCases.length}개의 오류 테스트 케이스 준비`);
  
  return {
    errorTestCases,
    
    // 자동 수정 테스트
    autoFixTests: [
      {
        name: '@startuml/@enduml 자동 추가',
        input: 'Alice -> Bob: Hello',
        expectedOutput: '@startuml\nAlice -> Bob: Hello\n@enduml'
      },
      {
        name: '화살표 자동 수정',
        input: '@startuml\nAlice >- Bob: Hello\n@enduml',
        expectedOutput: '@startuml\nAlice >-< Bob: Hello\n@enduml'
      }
    ],
    
    // 성능 테스트
    performanceTests: {
      smallFile: 'A'.repeat(100),
      mediumFile: 'A'.repeat(1000),
      largeFile: 'A'.repeat(10000),
      
      measure: (testName, fn) => {
        const start = performance.now();
        fn();
        const end = performance.now();
        console.log(`⚡ ${testName}: ${(end - start).toFixed(2)}ms`);
      }
    },
    
    // 실시간 검증 테스트
    realTimeValidation: {
      typeSimulation: (text, delay = 100) => {
        return new Promise(resolve => {
          let index = 0;
          const interval = setInterval(() => {
            if (index < text.length) {
              const partialText = text.substring(0, index + 1);
              // 검증 이벤트 시뮬레이션
              const event = new CustomEvent('codeValidation', {
                detail: { code: partialText, isComplete: false }
              });
              window.dispatchEvent(event);
              index++;
            } else {
              clearInterval(interval);
              // 최종 검증
              const event = new CustomEvent('codeValidation', {
                detail: { code: text, isComplete: true }
              });
              window.dispatchEvent(event);
              resolve();
            }
          }, delay);
        });
      }
    }
  };
};

// 에러 시각화 데모
const createErrorDemo = () => {
  const demoErrors = [
    {
      id: 'demo-error-1',
      severity: 'error',
      message: '@startuml 태그가 누락되었습니다.',
      suggestion: '문서 상단에 @startuml을 추가하세요.',
      line: 1,
      column: 1,
      autoFix: true
    },
    {
      id: 'demo-warning-1',
      severity: 'warning',
      message: '잘못된 화살표 문법을 사용했습니다.',
      suggestion: '-> 또는 --> 형태의 화살표를 사용하세요.',
      line: 3,
      column: 8,
      autoFix: true
    },
    {
      id: 'demo-info-1',
      severity: 'info',
      message: '더 명확한 참여자 이름을 사용하는 것을 권장합니다.',
      suggestion: '"User"보다는 "End User" 같은 구체적인 이름을 사용하세요.',
      line: 2,
      column: 12,
      autoFix: false
    }
  ];

  return demoErrors;
};

// 브라우저 테스트 도구
if (typeof window !== 'undefined') {
  window.errorTestUtils = {
    testErrorHandling,
    createErrorDemo,
    
    // 실시간 검증 테스트
    testRealTimeValidation: async () => {
      console.log('🔄 실시간 검증 테스트 시작');
      const { realTimeValidation } = testErrorHandling();
      
      await realTimeValidation.typeSimulation('@startuml\nAlice -> Bob: Hello\n@enduml', 150);
      console.log('✅ 실시간 검증 테스트 완료');
    },
    
    // 성능 벤치마크
    runPerformanceBenchmark: () => {
      console.log('🏃‍♂️ 성능 벤치마크 실행');
      const { performanceTests } = testErrorHandling();
      
      performanceTests.measure('소형 파일 검증', () => {
        // 실제 검증 로직 시뮬레이션
        for (let i = 0; i < 100; i++) {
          performanceTests.smallFile.split('\n');
        }
      });
      
      performanceTests.measure('중형 파일 검증', () => {
        for (let i = 0; i < 10; i++) {
          performanceTests.mediumFile.split('\n');
        }
      });
      
      performanceTests.measure('대형 파일 검증', () => {
        performanceTests.largeFile.split('\n');
      });
    },
    
    // 에러 패널 데모
    showErrorDemo: () => {
      console.log('🎨 에러 패널 데모');
      const demoErrors = createErrorDemo();
      
      const event = new CustomEvent('showErrorDemo', {
        detail: { errors: demoErrors }
      });
      window.dispatchEvent(event);
    }
  };
  
  console.log('🛠️ 오류 처리 테스트 도구가 window.errorTestUtils에 로드되었습니다.');
  console.log('사용법: window.errorTestUtils.testErrorHandling()');
}

export default {
  testErrorHandling,
  createErrorDemo
};
